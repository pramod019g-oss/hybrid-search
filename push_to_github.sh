#!/bin/bash
echo "=========================================="
echo "  Hybrid Search - Push to GitHub"
echo "=========================================="
echo ""
read -p "Paste your GitHub token and press Enter: " TOKEN
echo ""
echo "Step 1: Creating GitHub repository..."
curl -s -X POST https://api.github.com/user/repos \
  -H "Authorization: token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"hybrid-search","description":"Hybrid Search Engine combining BM25 + Vector search using FAISS and OpenAI embeddings","private":false}' > /dev/null
echo "Done!"
echo ""
echo "Step 2: Pushing code to GitHub..."
git remote remove origin 2>/dev/null
git remote add origin https://$TOKEN@github.com/pramod019g-oss/hybrid-search.git
git push -u origin main
echo ""
echo "=========================================="
echo "  SUCCESS! Your repo is live at:"
echo "  https://github.com/pramod019g-oss/hybrid-search"
echo "=========================================="
