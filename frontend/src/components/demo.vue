<template>
  <el-row justify="center">
    <div id="head">在线处理展示</div>
  </el-row>
  <el-row justify="center">
    <el-card class="up" shadow="never">
      <el-col :span="23" class="file_up">
        <el-upload
          class="upload-demo"
          drag
          ref="upload"
          :on-success="handleSuccess"
          :on-preview="handlePreview"
          :on-remove="handleRemove"
          :on-change="handleChange"
          :before-upload="beforeUpload"
          :multiple="false"
          :auto-upload="false"
          list-type="picture"
          :limit="1"
          :action="post_img_url"
        >
          <el-icon class="el-icon--upload"><upload-filled /></el-icon>
          <div class="el-upload__text">
            Drop file here or <em>click to upload</em>
          </div>
        </el-upload>
      </el-col></el-card
    >
  </el-row>
  <el-row justify="center">
    <el-card class="up" shadow="never">
      <el-col :span="23">
        <el-row justify="center" id="btns">
          <el-button type="primary" @click="res(0)" size="large"
            ><el-icon><View /></el-icon>查看原图</el-button
          >
          <el-button
            type="success"
            @click="
              show = true;
              res1 = res2 = false;
              show1 = !show1;
            "
            size="large"
            ><el-icon><View /></el-icon>显示块范</el-button
          >
          <el-button
            type="success"
            @click="
              show = true;
              res1 = res2 = false;
              show2 = !show2;
            "
            size="large"
            ><el-icon><View /></el-icon>显示沙砾</el-button
          >
          <el-button
            type="success"
            @click="
              show = true;
              res1 = res2 = false;
              show3 = !show3;
            "
            size="large"
            ><el-icon><View /></el-icon>显示黏土</el-button
          >
          <el-button type="info" @click="res(1)" size="large"
            ><el-icon><View /></el-icon>分析结果1</el-button
          >
          <el-button type="info" @click="res(2)" size="large"
            ><el-icon><View /></el-icon>分析结果2</el-button
          >
          <el-button type="danger" @click="handleClear" size="large">
            <el-icon><Delete /></el-icon>清空</el-button
          >
        </el-row>
      </el-col>
    </el-card>
  </el-row>
  <el-row justify="center">
    <el-card class="up" shadow="hover">
      <el-col :span="23">
        <el-row justify="center">
          <div class="img_box">
            <el-image :src="img_url" v-show="show" fit="cover" class="img" />
            <el-image :src="mask1" v-show="show1" fit="cover" class="img" />
            <el-image :src="mask2" v-show="show2" fit="cover" class="img" />
            <el-image :src="mask3" v-show="show3" fit="cover" class="img" />
            <el-image
              :src="analysis1"
              v-show="res1"
              fit="scale-down"
              class="img"
            />
            <el-image :src="analysis2" v-show="res2" fit="cover" class="img" />
          </div>
        </el-row>
      </el-col>
    </el-card>
  </el-row>
</template>
<style scoped>
#head {
  margin-top: 0.3rem;
  margin-bottom: 0.3rem;
  font-size: 1.8rem;
}
.btn_container {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-evenly;
  align-items: center;
}

.card {
  margin-top: 20px;
  width: 100%;
}
.up {
  padding: 0;
  margin-top: 10px;
  width: 100%;
}
/deep/.el-card__body {
  width: 100%;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: row;
  justify-content: center;
}
.center {
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
}

.file_up {
  margin-top: 10px;
  margin-bottom: 10px;
}
/deep/ .el-upload .el-upload-dragger {
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  height: 80px;
  padding: 0;
}
#btns {
  width: 100%;
  margin-top: 10px;
  margin-bottom: 10px;
}

.img_box {
  /* border: solid; */
  width: 550px;
  height: 550px;
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  position: relative;
}
.img {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}
</style>
<script setup>
import { UploadFilled } from "@element-plus/icons-vue";
import axios from "axios";
let post_img_url = $ref("https://mipdemo.cpolar.cn/upload");
let img_url = $ref("");
let upload = $ref();

let id = $ref();
let origin = $ref();
let mask1 = $ref();
let mask2 = $ref();
let mask3 = $ref();
let analysis1 = $ref();
let analysis2 = $ref();
let show = $ref(true);
let show1 = $ref(false);
let show2 = $ref(false);
let show3 = $ref(false);
let res1 = $ref(false);
let res2 = $ref(false);

const handleChange = (uploadFile, uploadFiles) => {
  axios
    .post(
      post_img_url,
      { image: uploadFile.raw, filename: uploadFile.name },
      {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      }
    )
    .then(function (response) {
      id = response.data;
      id = `09AG-110002`;
      img_url = `https://mipdemo.cpolar.cn/img/${id}.png`;
      mask1 = `https://mipdemo.cpolar.cn/img/${id}_mask1.png`;
      mask2 = `https://mipdemo.cpolar.cn/img/${id}_mask2.png`;
      mask3 = `https://mipdemo.cpolar.cn/img/${id}_mask3.png`;
      analysis1 = `https://mipdemo.cpolar.cn/img/${id}_analysis1.png`;
      analysis2 = `https://mipdemo.cpolar.cn/img/${id}_analysis2.png`;
      show1 = show2 = show3 = res1 = res2 = false;
      show = true;
    });
};
const handleRemove = (uploadFile, uploadFiles) => {};
const handlePreview = (file) => {};
const handleClear = () => {
  upload.clearFiles();
  id = `09AG-110002`;
  img_url = `https://mipdemo.cpolar.cn/img/${id}.png`;
  mask1 = `https://mipdemo.cpolar.cn/img/${id}_mask1.png`;
  mask2 = `https://mipdemo.cpolar.cn/img/${id}_mask2.png`;
  mask3 = `https://mipdemo.cpolar.cn/img/${id}_mask3.png`;
  analysis1 = `https://mipdemo.cpolar.cn/img/${id}_analysis1.png`;
  analysis2 = `https://mipdemo.cpolar.cn/img/${id}_analysis2.png`;
  show1 = show2 = show3 = res1 = res2 = false;
  show = true;
};

const res = (num) => {
  if (num == 0) {
    show = show1 = show2 = show3 = res1 = res2 = false;
    show = true;
  }
  if (num == 1) {
    show = show1 = show2 = show3 = res1 = res2 = false;
    res1 = true;
  }
  if (num == 2) {
    show = show1 = show2 = show3 = res1 = res2 = false;
    res2 = true;
  }
};
</script>
