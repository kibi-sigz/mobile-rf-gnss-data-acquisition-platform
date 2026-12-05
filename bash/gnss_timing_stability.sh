#!/bin/bash

OUTPUT="logs/gnss_timing_stability_$(date -u +%Y%m%d_%H%M%S).csv"

echo "utc_time,reference,stratum,system_offset,last_offset,rms_offset,frequency,residual_frequency,skew,root_dispersion,gps_reach,gps_offset,gps_error" > "$OUTPUT"

echo "GNSS PPS TIMING STABILITY TEST"
echo "Duration: 10 minutes"
echo "Sampling interval: 30 seconds"
echo "Output: $OUTPUT"
echo

for i in $(seq 1 21); do

    TRACKING=$(chronyc tracking)
    SOURCES=$(chronyc sources -v)

    UTC=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

    REF=$(echo "$TRACKING" | awk -F: '/Reference ID/ {gsub(/^[ \t]+/,"",$2); print $2}')
    STRATUM=$(echo "$TRACKING" | awk -F: '/Stratum/ {gsub(/^[ \t]+/,"",$2); print $2}')

    SYSTEM=$(echo "$TRACKING" | awk -F: '/System time/ {gsub(/^[ \t]+/,"",$2); print $2}')
    LAST=$(echo "$TRACKING" | awk -F: '/Last offset/ {gsub(/^[ \t]+/,"",$2); print $2}')
    RMS=$(echo "$TRACKING" | awk -F: '/RMS offset/ {gsub(/^[ \t]+/,"",$2); print $2}')
    FREQ=$(echo "$TRACKING" | awk -F: '/Frequency/ {gsub(/^[ \t]+/,"",$2); print $2}')
    RESIDUAL=$(echo "$TRACKING" | awk -F: '/Residual freq/ {gsub(/^[ \t]+/,"",$2); print $2}')
    SKEW=$(echo "$TRACKING" | awk -F: '/Skew/ {gsub(/^[ \t]+/,"",$2); print $2}')
    DISPERSION=$(echo "$TRACKING" | awk -F: '/Root dispersion/ {gsub(/^[ \t]+/,"",$2); print $2}')

    GPS_LINE=$(echo "$SOURCES" | awk '$2=="GPS" {print; exit}')

    GPS_REACH=$(echo "$GPS_LINE" | awk '{print $5}')
    GPS_OFFSET=$(echo "$GPS_LINE" | awk '{print $7}')
    GPS_ERROR=$(echo "$GPS_LINE" | awk '{print $8}')

    echo "\"$UTC\",\"$REF\",\"$STRATUM\",\"$SYSTEM\",\"$LAST\",\"$RMS\",\"$FREQ\",\"$RESIDUAL\",\"$SKEW\",\"$DISPERSION\",\"$GPS_REACH\",\"$GPS_OFFSET\",\"$GPS_ERROR\"" >> "$OUTPUT"

    echo "Sample $i / 21"
    echo "UTC: $UTC"
    echo "Reference: $REF | Stratum: $STRATUM"
    echo "System offset: $SYSTEM"
    echo "RMS offset: $RMS"
    echo "GPS reach: $GPS_REACH"
    echo "--------------------------------------"

    if [ "$i" -lt 21 ]; then
        sleep 30
    fi

done

echo
echo "TEST COMPLETED"
echo "Results saved to: $OUTPUT"
