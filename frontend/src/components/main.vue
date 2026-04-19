<template>
  <el-row justify="center">
    <el-card class="up" shadow="never">
      <el-row :gutter="0" justify="center">
        <el-col :span="23">
          <el-carousel
            type="card"
            :autoplay="false"
            width="100%"
            height="550px"
          >
            <el-carousel-item v-for="item in 10" :key="item">
              <el-image
                :src="`main/${item}.png`"
                fit="scale-down"
                class="img"
              />
            </el-carousel-item>
          </el-carousel>
        </el-col>
      </el-row>
    </el-card>
  </el-row>
</template>
<style scoped>
.up {
  padding: 0;
  margin-top: 5%;
  width: 100%;
}
.img {
  margin-top: 50px;
  border: solid;
}
</style>
<script setup></script>
