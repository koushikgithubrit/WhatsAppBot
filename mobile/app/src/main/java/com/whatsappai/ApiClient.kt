package com.whatsappai

import android.content.Context
import android.util.Log
import com.google.gson.Gson
import okhttp3.*
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.RequestBody.Companion.toRequestBody
import java.io.IOException
import java.util.concurrent.TimeUnit

class ApiClient(private val context: Context) {
    
    companion object {
        private const val TAG = "ApiClient"
        private val BASE_URL = "${BuildConfig.BACKEND_URL}/"
        private val JSON = "application/json; charset=utf-8".toMediaType()
    }
    
    private val client = OkHttpClient.Builder()
        .connectTimeout(30, TimeUnit.SECONDS)
        .readTimeout(30, TimeUnit.SECONDS)
        .build()
    
    private val gson = Gson()
    
    interface ApiCallback {
        fun onSuccess(result: Any)
        fun onError(error: String)
    }
    
    fun processVoice(
        text: String,
        language: String = "hindi",
        callback: ApiCallback
    ) {
        val requestBody = mapOf(
            "text" to text,
            "source_language" to language
        )
        
        val json = gson.toJson(requestBody)
        val body = json.toRequestBody(JSON)
        
        val request = Request.Builder()
            .url("${BASE_URL}translate-and-suggest")
            .post(body)
            .build()
        
        client.newCall(request).enqueue(object : Callback {
            override fun onFailure(call: Call, e: IOException) {
                Log.e(TAG, "API call failed", e)
                callback.onError(e.message ?: "Network error")
            }
            
            override fun onResponse(call: Call, response: Response) {
                if (response.isSuccessful) {
                    val responseBody = response.body?.string()
                    try {
                        val result = gson.fromJson(responseBody, VoiceResponse::class.java)
                        callback.onSuccess(result)
                    } catch (e: Exception) {
                        Log.e(TAG, "Error parsing response", e)
                        callback.onError("Failed to parse response")
                    }
                } else {
                    callback.onError("API error: ${response.code}")
                }
            }
        })
    }
    
    fun getSuggestions(
        message: String,
        sender: String,
        userIntent: String? = null,
        callback: ApiCallback
    ) {
        val requestBody = mutableMapOf(
            "message" to message,
            "sender" to sender
        )
        
        if (userIntent != null) {
            requestBody["user_intent"] = userIntent
        }
        
        val json = gson.toJson(requestBody)
        val body = json.toRequestBody(JSON)
        
        val request = Request.Builder()
            .url("${BASE_URL}suggest-reply")
            .post(body)
            .build()
        
        client.newCall(request).enqueue(object : Callback {
            override fun onFailure(call: Call, e: IOException) {
                Log.e(TAG, "API call failed", e)
                callback.onError(e.message ?: "Network error")
            }
            
            override fun onResponse(call: Call, response: Response) {
                if (response.isSuccessful) {
                    val responseBody = response.body?.string()
                    try {
                        val result = gson.fromJson(responseBody, SuggestionResponse::class.java)
                        callback.onSuccess(result)
                    } catch (e: Exception) {
                        Log.e(TAG, "Error parsing response", e)
                        callback.onError("Failed to parse response")
                    }
                } else {
                    callback.onError("API error: ${response.code}")
                }
            }
        })
    }

    fun checkBackend(callback: ApiCallback) {
        val request = Request.Builder()
            .url(BuildConfig.BACKEND_URL.removeSuffix("/api/mobile") + "/api/health")
            .get()
            .build()
        client.newCall(request).enqueue(object : Callback {
            override fun onFailure(call: Call, e: IOException) {
                callback.onError(e.message ?: "Network error")
            }

            override fun onResponse(call: Call, response: Response) {
                response.use {
                    if (it.isSuccessful) callback.onSuccess("Backend is reachable")
                    else callback.onError("API error: ${it.code}")
                }
            }
        })
    }
}

// Data classes for API responses
data class VoiceResponse(
    val original: String,
    val translation: String,
    val suggestions: List<String>
)

data class SuggestionResponse(
    val suggestions: List<String>,
    val count: Int,
    val message: String,
    val sender: String
)

