use crawlora_playstation::{Client, ModelPlaystationSearchResponseDoc, PlaystationSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .playstation
        .search(PlaystationSearchParams {
            term: Some("Gran Turismo".to_owned()),
            cc: Some("US".to_owned()),
            l: Some("en".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelPlaystationSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
