<template>
  <div class="background"></div>
  <div class="container">
    <el-menu
      :default-active="activeIndex"
      mode="horizontal"
      :router="true"
      :ellipsis="false"
      @select="handleSelect"
      background-color="#008080"
      text-color="#fff"
      active-text-color="#ebb563"
      style="border-radius: 3px; opacity: 0.85"
    >
      <el-menu-item index="/"
        ><span class="txt">青铜器范-显微影像处理</span></el-menu-item
      >
      <div style="flex-grow: 1" />
      <el-menu-item index="/show"
        ><span class="txt">成果展示</span></el-menu-item
      >
      <el-menu-item index="/demo"
        ><span class="txt">在线处理</span>
      </el-menu-item>
    </el-menu>
    <router-view />
  </div>
</template>

<script setup>
const activeIndex = $ref("1");
const handleSelect = (key, keyPath) => {};
</script>

<style>
.txt {
  font-family: "BiauKai", monospace, "楷体", "KaiTi", sans-serif;
  font: 1.5em KaiTi;
  margin-top: 10px;
  margin-bottom: 10px;
}
.background {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: url("https://mgf.hbtv.com.cn/hbsbwg2/root_bg.jpg");
  background-size: cover;
  opacity: 0.7; /* 背景图的透明度设置为0.5 */
  z-index: 0; /* 将背景图放在底层 */
}

.content {
  position: relative;
  z-index: 1; /* 将内容放在上层 */
}
</style>
