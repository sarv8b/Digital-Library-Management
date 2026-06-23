<template>
  <canvas ref="chartCanvas"></canvas>
</template>

<script setup>
import { ref, defineProps, onBeforeUpdate } from 'vue'
import Chart from 'chart.js/auto'

const props = defineProps(['salesData'])
const chartCanvas = ref(null)

onBeforeUpdate(() => {
  console.log(props)
  const chartData = {
    labels: props.salesData?.map((entry) => entry.month),
    datasets: [
      {
        label: 'Sales Count',
        data: props.salesData?.map((entry) => entry.sales_count),
        backgroundColor: 'rgba(75, 192, 192, 0.2)',
        borderColor: 'rgba(75, 192, 192, 1)',
        borderWidth: 1
      }
    ]
  }

  const chartOptions = {
    scales: {
      y: {
        beginAtZero: true
      }
    }
  }

  const ctx = chartCanvas.value.getContext('2d')
  new Chart(ctx, {
    type: 'line',
    data: chartData,
    options: chartOptions
  })

  console.log(props)
})
</script>
