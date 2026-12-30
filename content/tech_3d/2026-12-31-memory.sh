# LiteLLM memory: save one note
curl -X POST $PROXY/v1/memory \
 -H "Authorization: Bearer $KEY" \
 -H "Content-Type: application/json" \
 -d '{"key": "team:deploy",
      "value": "staging first"}'

# read it back by its key
curl $PROXY/v1/memory/team:deploy \
 -H "Authorization: Bearer $KEY"
