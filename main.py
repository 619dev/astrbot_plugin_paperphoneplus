from astrbot.api.star import Context, Star, register


@register(
    name="astrbot_plugin_paperphoneplus",
    author="619dev",
    desc="PaperPhone Plus 平台适配器插件，使 AstrBot 能以普通用户身份接入 PaperPhone Plus 即时通讯（Rust 后端版本）。",
    version="1.0.0",
)
class PaperPhonePlusPluginStar(Star):
    def __init__(self, context: Context):
        super().__init__(context)

        # Import the adapter to trigger @register_platform_adapter
        from .paperphoneplus_adapter import PaperPhonePlusAdapter  # noqa: F401

        if hasattr(self, "logger") and self.logger is not None:
            self.logger.info(
                "PaperPhonePlusPluginStar 初始化成功，PaperPhonePlusAdapter 已注册。"
            )
        else:
            print(
                "[INFO] PaperPhonePlusPluginStar initialized. "
                "PaperPhonePlusAdapter registered."
            )
