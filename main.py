"""Entry point for the 6DOF drone simulator."""

from config.sim_config import SimConfig
from simulation.simulator import Simulator
from utils.logger import setup_logger


def main() -> None:
    logger = setup_logger("drone_sim")
    config = SimConfig()
    sim = Simulator(config)
    logger.info("Starting simulation (duration=%.1fs, dt=%.4fs)", config.duration, config.dt)
    sim.run()
    logger.info("Simulation complete")


if __name__ == "__main__":
    main()
