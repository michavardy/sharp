import click
import cv2

@click.command()
@click.argument("image_path", type=click.Path(exists=True))
def main(image_path):
    """Example CLI that opens an image using OpenCV."""
    img = cv2.imread(image_path)
    if img is None:
        click.echo("Could not read image.")
        return
    click.echo(f"Loaded image with shape: {img.shape}")

if __name__ == "__main__":
    main()
