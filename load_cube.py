import argparse
from omni.isaac.lab.app import AppLauncher

parser = argparse.ArgumentParser(description="Isaac Lab 1.2.0 官方空场景加载URDF方块")
AppLauncher.add_app_launcher_args(parser)
args_cli = parser.parse_args()
app_launcher = AppLauncher(args_cli)
simulation_app = app_launcher.app

from omni.isaac.lab.sim import SimulationCfg, SimulationContext
import omni.isaac.lab.sim as sim_utils
from omni.isaac.lab.assets import ArticulationCfg, Articulation

# ===================== Isaac Lab 1.2.0  =====================
BOX_CFG = ArticulationCfg(
    prim_path="/World/box",  
    spawn=sim_utils.UsdFileCfg(
        usd_path="./my_first_robot.usd"
    )
)
# ========================================================================

def main():
   
    sim_cfg = SimulationCfg(dt=0.01)
    sim = SimulationContext(sim_cfg)
    sim.set_camera_view([1.5, 1.5, 1.0], [0.0, 0.0, 0.0])

    # 生成方块
    box = Articulation(BOX_CFG)

    sim.reset()
    print("[INFO]: 方块加载成功！")

    while simulation_app.is_running():
        sim.step()

if __name__ == "__main__":
    main()
    simulation_app.close()
