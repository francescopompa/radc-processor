#!/bin/bash

#PBS -N Preprocessing
#PBS -o /nfs/scratch/$USER/jobs/results_$PBS_JOBID.out
#PBS -e /nfs/scratch/$USER/jobs/results_$PBS_JOBID.err
#PBS -l walltime=24:00:00
#PBS -l mem=16000mb,ncpus=16
#PBS -q gs-custom

#SBATCH --job-name=Preprocessing
#SBATCH --partition=tesla
#SBATCH --cpus-per-task=16
#SBATCH --output=/kalinka/storage/darkmatter/lngs-neutron-detector/%u/jobs/results_%j.out
#SBATCH --time=48:00:00 ##Runtime in D-HH:MM:SS

# it must be run as the following:
# qsub -F "-f -r ALMOND/sensitivity_GATOR" preprocessData.sh

if [[ -n "${PBS_JOBID:-}" ]]; then
    exec 1>/nfs/scratch/$USER/jobs/results_$PBS_JOBID.out
    exec 2>/nfs/scratch/$USER/jobs/results_$PBS_JOBID.err
    __conda_setup="$('/nfs/almond/$USER/miniconda3/bin/conda' 'shell.bash' 'hook' 2> /dev/null)"
    if [ $? -eq 0 ]; then
        eval "$__conda_setup"
    else
        if [ -f "/nfs/almond/$USER/miniconda3/etc/profile.d/conda.sh" ]; then
            . "/nfs/almond/$USER/miniconda3/etc/profile.d/conda.sh"
        else
            export PATH="/nfs/almond/$USER/miniconda3/bin:$PATH"
        fi
    fi
    unset __conda_setup
fi

eval "$(conda shell.bash hook)"
conda activate ALMOND
preprocessData "$@"