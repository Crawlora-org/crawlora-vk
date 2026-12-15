use crawlora_vk::{Client, ModelVkVkresponseDoc, VkMusicArtistParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .vk
        .music_artist(VkMusicArtistParams {
            artist_id: Some("morgenshtern".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelVkVkresponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
