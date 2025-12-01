include config.env

# 1. Get everything Git tracks inside TARGET_DIR
#		--cached: tracked files
# 		--others: untracked files
#		--exclude-standard: respect .gitignore
PROJECT_FILES := $(shell git ls-files $(TARGET_DIR) --exclude-standard --cached --others)

# 2. Generate timestamp
NOW := $(shell date +"%Y%m%d_%H%M%S")

# ----------------------------------------------------------------------
# TARGETS
# ----------------------------------------------------------------------

.PHONY: help cat pack diff setup clean

help:  	# Show the help message
	@echo "Usage: make [target]"
	@echo ""
	@echo "Targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS =":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

cat: 	# Concatenate all source files into one Markdown file for LLMs
	@mkdir -p $(OUTPUT_DIR)
	@echo "Concatenating $(words $(PROJECT_FILES)) files..."
	@$(PYTHON_CMD) cat.py $(PROJECT_FILES) --output $(OUTPUT_DIR)/$(PROJECT_NAME)_$(NOW).md

pack:	# Compress all source files
	@mkdir -p $(OUTPUT_DIR)
	@echo "Compressing $(words $(PROJECT_FILES)) files..."
	@$(PYTHON_CMD) pack.py $(PROJECT_FILES) --output $(OUTPUT_DIR)/$(PROJECT_NAME)_$(NOW).zip

diff:	# Show staged git diffs
	@mkdir -p $(OUTPUT_DIR)
	@git diff --cached > $(OUTPUT_DIR)/staged.diff
	@echo "Diff generated at $(OUTPUT_DIR)/staged.diff"
	@code $(OUTPUT_DIR)/staged.diff 2>/dev/null || cat $(OUTPUT_DIR)/staged.diff

setup:	# Install requirements found in the target directory
	@if [ -f "$(TARGET_DIR)/requirements.txt" ]; then \
		echo "Install dependencies..."; \
		pip install -r $(TARGET_DIR)/requirements.txt; \
	else \
		echo "No requirements.txt found in $(TARGET_DIR)"; \
	fi

clean: 	# Remove the temporary directory
	@rm -rf $(OUTPUT_DIR)
	@echo "Cleaned $(OUTPUT_DIR)"
