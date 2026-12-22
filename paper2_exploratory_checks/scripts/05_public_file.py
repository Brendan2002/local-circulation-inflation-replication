"""Write the shareable county file: adds the median-age columns and drops the Penn State columns, whose terms give no permission to repost.
Usage: 05_public_file.py BUILD_DIR RAW_DIR DATA_DIR"""
import importlib.util, os, sys
O, R, DATA = sys.argv[1:4]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], O, R]
sp = importlib.util.spec_from_file_location("v", f"{HERE}/04_paper2_v4_spec.py"); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
PENN = ["n05", "scpop05", "sk05_x", "scpop09", "sk09_x", "assn05", "sk05", "sk09"]
D = v.e.D.drop(columns=PENN + [f"rucc_{k}" for k in range(1, 10)]).join(v.M)
os.makedirs(DATA, exist_ok=True); D.to_csv(f"{DATA}/county_frame.csv"); print(D.shape)
