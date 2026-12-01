package com.example.roomcontrol

import android.os.Bundle
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.lifecycleScope
import androidx.lifecycle.repeatOnLifecycle
import com.example.roomcontrol.databinding.ActivityControlBinding
import com.example.roomcontrol.wleno.ConnState
import com.example.roomcontrol.wleno.Wleno
import com.example.roomcontrol.wleno.WlenoMessage
import kotlinx.coroutines.launch
import org.json.JSONArray
import org.json.JSONObject

class ControlActivity : AppCompatActivity() {
    private lateinit var binding: ActivityControlBinding
    private val client get() = Wleno.client

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        binding = ActivityControlBinding.inflate(layoutInflater)
        setContentView(binding.root)
        ViewCompat.setOnApplyWindowInsetsListener(binding.main) { view, insets ->
            val bars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            val gap = (16 * resources.displayMetrics.density).toInt()
            view.setPadding(bars.left + gap, bars.top + gap, bars.right + gap, bars.bottom + gap)
            insets
        }
        binding.onButton.setOnClickListener {
            // TODO 2b: 선택한 조명을 켠다.
        }
        binding.offButton.setOnClickListener {
            // TODO 2c: 선택한 조명을 끈다.
        }
        binding.pwmButton.setOnClickListener {
            // TODO 3a: 선택한 조명에 밝기 막대 값을 적용한다.
        }
        binding.allOffButton.setOnClickListener {
            // TODO 3b: 방 조명을 모두 끈다.
        }
        binding.sensorButton.setOnClickListener {
            // TODO 4a: 온습도를 한 번 요청한다.
        }
        binding.backButton.setOnClickListener { finish() }
        lifecycleScope.launch {
            repeatOnLifecycle(Lifecycle.State.STARTED) {
                client.connectionState.collect { state ->
                    // TODO 1: 상태를 표시하고, 준비됐을 때만 제어 버튼 다섯 개를 켠다.
                    //         준비되지 않았으면 resultText에 다시 연결 안내를 보인다.
                }
            }
        }
    }

    private fun selectedLamp(): Int {
        // TODO 2a: 책상 조명을 선택했으면 0, 침대 조명이면 1을 돌려준다.
        return 0
    }

    private fun send(command: String) {
        if (!client.isReady) return
        binding.resultText.text = "응답 대기 중"
        binding.commandText.text = "보냄: $command"
        client.send(command)
    }

    override fun onStart() {
        super.onStart()
        client.onMessage { line ->
            binding.responseText.text = "받음: $line"
            try {
                if (WlenoMessage.event(line) == "input") {
                    showInput(line)
                    return@onMessage
                }
                val result = WlenoMessage.result(line)
                binding.resultText.text = when (result) {
                    "ok" -> "요청 완료"
                    "err", "fail" -> "요청 실패: ${WlenoMessage.message(line) ?: line}"
                    else -> "기타 응답"
                }
                if (result == "ok" && WlenoMessage.value(line) != null) showSensor(line)
            } catch (e: Exception) {
                binding.resultText.text = "응답 형식을 확인하세요."
            }
        }
    }

    private fun showSensor(line: String) {
        // TODO 4b: value 문자열을 JSONArray로 읽어 실내 온도와 습도를 표시한다.
    }

    private val inputHistory = mutableListOf<String>()

    private fun showInput(line: String) {
        // TODO 5: index와 value를 읽어 호출 이력에 한 줄 추가하고 최근 20줄만 표시한다.
        //         결과 글자(resultText)는 호출 수신으로 바꾼다.
    }

    override fun onStop() {
        client.onMessage(null)
        client.disconnect()
        super.onStop()
    }
}
