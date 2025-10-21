#!/bin/bash

echo "Checking if Astro CLI is installed..."

if ! command -v astro &> /dev/null
then
    echo "Astro CLI is not installed. Please install it from https://docs.astronomer.io/astro/cli/install"
    exit 1
fi

echo "Astro CLI is already installed."

echo "Starting Astro Airflow environment..."

astro dev start
