<template>
  <el-dialog v-model="show" center :fullscreen="true">
    <el-row :gutter="0" justify="center">
      <el-image
        style="width: 400px; height: 400px; margin-top: 100px"
        :src="results[show_index]"
        fit="cover"
      />
    </el-row>
  </el-dialog>

  <el-card style="margin-top: 10px; padding: 0" shadow="never">
    <el-row :gutter="0" justify="center">
      <div id="head">分割成果展示</div>
    </el-row>
  </el-card>

  <el-card style="margin-top: 10px; padding: 0" shadow="never">
    <el-scrollbar class="bar">
      <el-row :gutter="0" justify="space-evenly">
        <el-col :span="11" v-for="i in 4" class="col">
          <el-card shadow="hover" class="img_box">
            <el-image
              :src="previews[i]"
              @click="showImg(i)"
              fit="fill"
              class="img"
            />
          </el-card>
        </el-col>
      </el-row>
    </el-scrollbar>
  </el-card>
</template>
<style scoped>
.bar {
  height: 78vh;
}
#head {
  margin-top: 0.3rem;
  margin-bottom: 0.3rem;
  font-size: 1.8rem;
}
#body {
  width: 80%;
}
/deep/.el-card__body {
  padding: 0;
}
.col {
  display: flex;
  flex-direction: row;
  justify-content: center;
}
.img_box {
  padding: 0;
  margin: 10px;

  width: 300px;
  height: 300px;
}
.row {
  margin-top: 20px;
  margin-bottom: 20px;
}
.aaa {
  display: flex;
  flex-direction: row;
  justify-content: center;
  margin-top: 20px;
  margin-bottom: 20px;
}
.img {
  width: 100%;
  height: 100%;
  opacity: 0.6;
}
.img:hover {
  opacity: 1;
}
</style>
<script setup>
let show = $ref(false);
let show_index = $ref();
let previews = $ref([""]);
let results = $ref([""]);

for (let i = 1; i <= 9; i++) {
  previews.push(`previews/${i}.png`);
  results.push(`results/${i}.png`);
}

const showImg = (index) => {
  show = !show;
  show_index = index;
};
</script>
