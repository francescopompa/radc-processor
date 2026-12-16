#! /bin/bash

#PBS -N reduceDataNeutronBackground
#PBS -o /nfs/scratch/$USER/jobs/results_$PBS_JOBID.out
#PBS -e /nfs/scratch/$USER/jobs/results_$PBS_JOBID.err
#PBS -l walltime=24:00:00
#PBS -l mem=32000mb
#PBS -q gs-custom

#SBATCH --job-name=Preprocessing
#SBATCH --partition=tesla
#SBATCH --cpus-per-task=16
#SBATCH --output=/kalinka/storage/darkmatter/lngs-neutron-detector/%u/jobs/results_%j.out
#SBATCH --time=48:00:00 ##Runtime in D-HH:MM:SS

# it must be run as the following:
# qsub -F "-d neutronBackground_GATOR" dataAnalysisNeutronBackground.sh
# it depends on ROOT therefore you must run it in the container
# if you change something, you have to rebuild the container with the script in the ALMOND singularity repository
# otherwise, just use the location of the script in your local repository

if [[ -n "${PBS_JOBID:-}" ]]; then
    exec 1>/nfs/scratch/$USER/jobs/results_$PBS_JOBID.out
    exec 2>/nfs/scratch/$USER/jobs/results_$PBS_JOBID.err
fi


singularity exec --bind /nfs/ /nfs/almond/ALMOND_ULITE.simg reduceDataNeutronBackground_v2 "$@"
# singularity exec --bind /nfs/ /nfs/almond/ALMOND_ULITE.simg reduceDataWithClusters "$@"
# singularity exec --bind /nfs/ /nfs/almond/ALMOND_ULITE.simg python -u /users/p/$USER/software/radc-processor/analysisScripts/reduceDataNeutronBackground.py "$@"




