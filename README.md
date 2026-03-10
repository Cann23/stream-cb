# stream-cb

STREAM benchmark

## User supplies numbers to CB tool
./add_cb.py -application "MyApp" -region "Test" -value "bandwidth=50 GB/s" "FP_rate=30 GF/s" "latency=10 ms" "runtime=6000 ms"

## Create some random data to storage
python generate_data.py

python generate_data.py count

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
- python3 add_cb.py -application "GitLabCI" -region "TestCluster" -value $METRIC_ARGS

# 2- run the script with generated arguments
#- python3 add_cb.py $CONTEXT_ARGS -value $METRIC_ARGS

# 3- run the script with fixed arguments for testing
#- python3 ./add_cb.py -application "MyApp" -region "Test" -value "bandwidth=50 GB/s" "FP_rate=30 GF/s" "latency=10 ms" "runtime=6000 ms"