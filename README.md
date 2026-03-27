# STREAM benchmark

## User supplies numbers to CB tool
./add_cb.py -application "STREAM" -region "TestCluster" -value "Copy=23526.3MB/s" "Scale=17374.0MB/s" "Add=19743.3MB/s" "Triad=19625.5MB/s"

## Read data from storage
python read_data.py

## Export data to data.json
python export_data.py

## Visualization
python3 -m http.server 8000

http://localhost:8000/dashboard.html

## Cx system
Step 1 Create and Fill DB

Step 2 Verify DB Content

## RUN Options
# 1- run the script with specified arguments with random values
- python3 add_cb.py -application "STREAM" -region "TestCluster" -value $METRIC_ARGS

# 2- run the script with generated arguments
#- python3 add_cb.py $CONTEXT_ARGS -value $METRIC_ARGS

# 3- run the script with fixed arguments for testing
#- python3 ./add_cb.py -application "STREAM" -region "TestCluster" -value "Copy=23526.3MB/s" "Scale=17374.0MB/s" "Add=19743.3MB/s" "Triad=19625.5MB/s"