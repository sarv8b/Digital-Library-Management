<template>
  <div
    :style="{
      backgroundColor: bgColor,
      width: boxWidth,
      height: boxHeight,
      color: textColor,
      borderRadius: borderRadius
    }"
  >
    <slot></slot>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  boxWidth: {
    type: String,
    default: '300px' // default width
  },
  boxHeight: {
    type: String,
    default: '200px' // default height
  },
  bgColor: {
    type: String,
    default: '#D3D3D3' // default background color
  },
  borderRadius: {
    type: String,
    default: '32px' // default border radius
  }
})

const textColor = computed(() => {
  // Function to calculate contrasting text color
  const hex = props.bgColor.replace('#', '')
  const r = parseInt(hex.substring(0, 2), 16)
  const g = parseInt(hex.substring(2, 4), 16)
  const b = parseInt(hex.substring(4, 6), 16)
  const brightness = (r * 299 + g * 587 + b * 114) / 1000
  return brightness > 125 ? '#000' : '#fff'
})
</script>

<style scoped>
/* Add any additional styling here */
/* div {
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
  } */

div {
  /* display: flex;
  align-items: center;
  justify-content: center; */
  font-size: 1.5rem;
  box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(0, 0, 0, 0.1);

  padding: 10px;
  /* Use props for dynamic borderRadius */
}

div:hover {
  box-shadow: 0 8px 16px 0 rgba(0, 0, 0, 0.2);
  transform: translateY(-2px);
}
/* 
slot {
  text-align: center;
} */
</style>
