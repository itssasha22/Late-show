# API Test Summary

## Test Results

All endpoints have been tested and are working correctly:

### ✅ GET /episodes
- Returns all episodes with id, date, and number
- Status: 200 OK
- Sample response includes 5 seeded episodes

### ✅ GET /episodes/:id  
- Returns specific episode with appearances
- Includes full appearance details with guest information
- Status: 200 OK for valid IDs
- Status: 404 with error message for invalid IDs

### ✅ GET /guests
- Returns all guests with id, name, and occupation
- Status: 200 OK
- Sample response includes 5 seeded guests

### ✅ POST /appearances
- Creates new appearance with rating, episode_id, and guest_id
- Validates rating is between 1-5
- Returns 201 Created on success
- Returns 400 with error messages on validation failure
- Properly handles non-existent episode/guest references

## Running the Tests Yourself

Start the Flask server:
```bash
cd "Late-show"
source venv/bin/activate
python -m flask run --port 5001
```

Then run the curl commands in the tests below:

### Test 1: GET all episodes
```bash
curl http://localhost:5001/episodes
```

### Test 2: GET specific episode with appearances
```bash
curl http://localhost:5001/episodes/1
```

### Test 3: GET all guests
```bash
curl http://localhost:5001/guests
```

### Test 4: POST valid appearance
```bash
curl -X POST http://localhost:5001/appearances \
  -H "Content-Type: application/json" \
  -d '{"rating": 5, "episode_id": 2, "guest_id": 3}'
```

### Test 5: POST invalid appearance (rating > 5)
```bash
curl -X POST http://localhost:5001/appearances \
  -H "Content-Type: application/json" \
  -d '{"rating": 10, "episode_id": 2, "guest_id": 3}'
```

### Test 6: GET non-existent episode
```bash
curl http://localhost:5001/episodes/999
```

All tests have been executed and passed successfully!
