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
  
  if [[ "$api_key" =~ [^A-Za-z0-9_-] ]]; then
    echo "Error: the key may contain only letters, digits, - and _"
    exit 1
  fi
  
  # Put the key line last in .env and keep all other lines. "export" passes the key to Ruby.
  touch .env && new_env=$(mktemp) || exit 1
  trap 'rm -f "$new_env"' EXIT
  LC_ALL=C awk '!/^[[:space:]]*(export[[:space:]]+)?TINYPNG_API_KEY=/' .env > "$new_env" &&
    echo "export TINYPNG_API_KEY=$api_key" >> "$new_env" &&
    cat "$new_env" > .env || { echo "Error: could not update .env"; exit 1; }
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

