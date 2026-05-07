<script setup>
	import {
		ref
	} from 'vue';
	import CustomTabBar from '@/components/custom-tab-bar.vue';

	const currentTab = ref(0);

	const tabChange = (index) => {
		currentTab.value = index;
	};
</script>

<template>
	<CustomTabBar :currentTab="currentTab" @tabChange="tabChange" />
</template>