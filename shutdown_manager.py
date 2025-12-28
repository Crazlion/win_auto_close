import os
import subprocess
import platform
import datetime

class ShutdownManager:
    """
    负责处理系统关机命令的逻辑类。
    遵循「单一职责原则」，仅负责与系统关机相关的操作。
    """

    def __init__(self):
        self._is_windows = platform.system() == "Windows"

    def schedule_shutdown(self, seconds: int) -> bool:
        """
        安排在指定秒数后关机。
        
        Args:
            seconds: 关机前的倒计时秒数。
            
        Returns:
            bool: 命令是否成功执行。
        """
        if not self._is_windows:
            return False
        
        try:
            # /s 关机, /t 指定时间（秒）
            command = f"shutdown /s /t {seconds}"
            subprocess.run(command, shell=True, check=True)
            return True
        except subprocess.CalledProcessError:
            return False

    def cancel_shutdown(self) -> bool:
        """
        取消之前安排的关机。
        
        Returns:
            bool: 命令是否成功执行。
        """
        if not self._is_windows:
            return False
        
        try:
            # /a 取消关机
            subprocess.run("shutdown /a", shell=True, check=True)
            return True
        except subprocess.CalledProcessError:
            return False

    @staticmethod
    def calculate_seconds_to_datetime(target_datetime: datetime.datetime) -> int:
        """
        计算从现在到指定日期时间的秒数。
        
        Args:
            target_datetime: 目标关机日期时间。
            
        Returns:
            int: 距离目标的秒数。
        """
        now = datetime.datetime.now()
        
        if target_datetime <= now:
            return 0
            
        delta = target_datetime - now
        return int(delta.total_seconds())

    @staticmethod
    def calculate_seconds_to_time(target_time: datetime.time) -> int:
        """
        计算从现在到指定时间的秒数（默认为今天或明天）。
        
        Args:
            target_time: 目标关机时间。
            
        Returns:
            int: 距离目标的秒数。
        """
        now = datetime.datetime.now()
        target_datetime = datetime.datetime.combine(now.date(), target_time)
        
        # 如果目标时间已过，则认为是明天
        if target_datetime <= now:
            target_datetime += datetime.timedelta(days=1)
            
        delta = target_datetime - now
        return int(delta.total_seconds())
