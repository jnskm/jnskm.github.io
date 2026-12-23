#!/bin/bash
# Setup script for automatic local image compression
# Run this once to set up automatic compression

echo "Setting up automatic image compression..."
echo ""

# Check if API key is already set
if [ -z "$TINYPNG_API_KEY" ]; then
  echo "Please enter your TinyPNG API key:"
  echo "  (Get it from: https://tinypng.com/developers)"
  read -r api_key
  
  if [ -z "$api_key" ]; then
    echo "Error: API key is required"
    exit 1
  fi
  
  # Add to .env file
  touch .env && new_env=$(mktemp) || exit 1
  KEY="$api_key" awk '/^[[:space:]]*(export[[:space:]]+)?TINYPNG_API_KEY=/ { $0 = substr($0, 1, index($0, "=")) ENVIRON["KEY"]; found = 1 } { print }
    END { if (!found) print "TINYPNG_API_KEY=" ENVIRON["KEY"] }' .env > "$new_env" && cat "$new_env" > .env || exit 1
  rm -f "$new_env"
  echo ""
  echo "✅ API key saved to .env file"
  echo ""
  echo "To use it, run: source .env"
  echo "Or add this to your ~/.zshrc or ~/.bashrc:"
  echo "  export TINYPNG_API_KEY='$api_key'"
  echo ""
else
  echo "✅ API key is already set"
  echo ""
fi

# Check if pre-commit hook is installed
if [ -x .git/hooks/pre-commit ]; then
  echo "✅ Git pre-commit hook is installed"
  echo "   Images will be automatically compressed when you commit"
else
  echo "⚠️  Git pre-commit hook not installed; images are not compressed on commit"
  echo "   Compress manually: ruby scripts/compress_images.rb"
fi

echo ""
echo "Setup complete!"

