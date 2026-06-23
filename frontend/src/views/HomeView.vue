<template>
  <div class="hero-section">
    <transition name="fade">
      <div :key="currentIndex" class="slide">
        <div
          class="slide-bg"
          :style="{ backgroundImage: 'url(/src/assets/' + slides[currentIndex].image + ')' }"
        ></div>

        <div class="slide-overlay">
          <div
            class="text-item"
            :style="{ color: currentColor.color, textShadow: currentColor.shadow }"
          >
            {{ slides[currentIndex].quote }}
          </div>

          <div class="cta-buttons">
            <router-link to="/register" class="btn btn-success btn-lg me-3">Start Your Journey</router-link>
            <router-link to="/login" class="btn btn-outline-light btn-lg">Login</router-link>
          </div>
        </div>
      </div>
    </transition>
  </div>
</template>

<script>
export default {
  name: 'HomeView',

  data() {
    return {
      currentIndex: 0,

      // har slide me sirf image aur ek single quote — center pe hamesha
      slides: [
        { image: 'temple.jpg', quote: '"Every Temple Trek Is A Journey Within"' },
        { image: 'beach.jpg', quote: '"Where The Land Ends, Adventure Begins"' },
        { image: 'mountain.jpg', quote: '"The Mountains Are Calling, And I Must Go" — John Muir' },
        { image: 'waterfall.jpg', quote: '"Let The Waterfall Wash Your Worries Away"' },
        { image: 'lake.jpg', quote: '"Still Waters Run Deep"' },
        { image: 'hillstation.jpg', quote: '"Life Is Better In The Hills"' },
        { image: 'cave.jpg', quote: '"Dare To Explore The Unknown"' }
      ],

      // har slide ke liye computed color/shadow yaha store hoga
      colors: []
    }
  },

  computed: {
    currentColor() {
      return this.colors[this.currentIndex] || { color: '#ffffff', shadow: '2px 2px 12px rgba(0,0,0,0.9)' }
    }
  },

  methods: {
    nextSlide() {
      this.currentIndex = (this.currentIndex + 1) % this.slides.length
    },

    // image ke CENTER hisse ka average brightness nikalo (kyunki text hamesha center pe hai)
    getCenterBrightness(img) {
      const w = 60, h = 40
      const canvas = document.createElement('canvas')
      canvas.width = w
      canvas.height = h
      const ctx = canvas.getContext('2d')
      ctx.drawImage(img, 0, 0, w, h)

      let pixels
      try {
        pixels = ctx.getImageData(0, 0, w, h).data
      } catch (e) {
        return null // cross-origin tainted canvas, skip
      }

      // sirf center ka 50% crop check karo (x: 25%-75%, y: 25%-75%)
      const x0 = Math.floor(w * 0.25), x1 = Math.floor(w * 0.75)
      const y0 = Math.floor(h * 0.25), y1 = Math.floor(h * 0.75)

      let sum = 0, count = 0
      for (let y = y0; y < y1; y++) {
        for (let x = x0; x < x1; x++) {
          const idx = (y * w + x) * 4
          const r = pixels[idx], g = pixels[idx + 1], b = pixels[idx + 2]
          sum += 0.299 * r + 0.587 * g + 0.114 * b
          count++
        }
      }
      return sum / count
    },

    colorForBrightness(mean) {
      if (mean < 130) {
        return { color: '#ffffff', shadow: '0 2px 12px rgba(0,0,0,0.85), 0 0px 30px rgba(0,0,0,0.55)' }
      }
      return { color: '#15141f', shadow: '0 2px 10px rgba(255,255,255,0.9), 0 0px 24px rgba(255,255,255,0.6)' }
    },

    analyzeSlide(slide, index) {
      const img = new Image()
      img.crossOrigin = 'anonymous'
      img.onload = () => {
        const mean = this.getCenterBrightness(img)
        if (mean === null) return
        this.colors[index] = this.colorForBrightness(mean)
      }
      img.src = '/src/assets/' + slide.image
    }
  },

  mounted() {
    this.slides.forEach((slide, index) => this.analyzeSlide(slide, index))
    setInterval(this.nextSlide, 6000)
  }
}
</script>

<style scoped>
.hero-section {
  height: 90vh;
  position: relative;
  overflow: hidden;
  background: #000; /* opacity wale image ke peeche thoda dark base */
}

.slide {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 90vh;
}

/* background image ka apna layer - sirf isi pe opacity lagayi hai */
.slide-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  opacity: 0.88; /* "static" muted look - 85 chahiye to yaha 0.85 kar dena */
}

.slide-overlay {
  height: 100%;
  width: 100%;
  position: relative;
}

.slide-overlay::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(to bottom, rgba(0, 0, 0, 0) 70%, rgba(0, 0, 0, 0.35) 100%);
  pointer-events: none;
}

.text-item {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  max-width: 700px;
  text-align: center;
  font-size: 2.6rem;
  font-weight: 800;
  font-style: italic;
  line-height: 1.3;
  transition: color 0.4s ease, text-shadow 0.4s ease;
}

.cta-buttons {
  position: absolute;
  bottom: 40px;
  left: 50%;
  transform: translateX(-50%);
  white-space: nowrap;
  z-index: 10;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 1.2s ease-in-out;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>