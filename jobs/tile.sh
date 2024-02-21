#!/bin/bash

#SBATCH --job-name=UBC_OCEAN
#SBATCH --account=sjh15

#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=64000
#SBATCH --time=1-00:00:00

#SBATCH --mail-type=ALL
#SBATCH --mail-user=sjh15@mail.aub.edu

source .venv/bin/activate

export OPENCV_IO_MAX_IMAGE_PIXELS=100000000000000000

python ./src/main.py
