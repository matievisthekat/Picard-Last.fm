from picard.plugin3.api import PluginApi, OptionsPage
import pylast


class MyOptionsPage(OptionsPage):
    NAME = 'picard_last.fm'
    TITLE = 'Picard-Last.fm'
    PARENT = 'plugins'
    OPTIONS: ClassVar[PageOptionConfigs] = {
        'KEY': {'widgets': ['key_input']},
        'SECRET': {'widgets': ['secret_input']},
        'USERNAME': {'widgets': ['username_input']},
        'PASSWORD': {'widgets': ['password_input']},
    }
    
    def __init__(self):
        super().__init__()
        # Initialize the UI here

    def load(self):
        # Load from plugin config
        self.key_input.setText(self.api.plugin_config['KEY'])
        self.secret_input.setText(self.api.plugin_config['SECRET'])
        self.username_input.setText(self.api.plugin_config['USERNAME'])
        self.password_input.setText(self.api.plugin_config['PASSWORD'])


    # def save(self):
        # Save to plugin config
        # self.api.plugin_config['KEY'] = self.key_input.text()
        # self.api.plugin_config['SECRET'] = self.secret_input.text()
        # self.api.plugin_config['USERNAME'] = self.username_input.text()
        # self.api.plugin_config['PASSWORD'] = self.password_input.text()


def enable(api: PluginApi):
    """Called when plugin is enabled"""

    api.plugin_config.register_option("KEY", "")
    api.plugin_config.register_option("SECRET", "")
    api.plugin_config.register_option("USERNAME", "")
    api.plugin_config.register_option("PASSWORD", "")
    api.register_options_page(MyOptionsPage)


    def on_album_loaded(album, metadata):
        # Do something with album metadata

        KEY = api.plugin_config["KEY"]
        SECRET = api.plugin_config["SECRET"]
        username = api.plugin_config["USERNAME"]
        password_hash = pylast.md5(api.plugin_config["PASSWORD"])
        txt = """soundtrack, score, Instrumental, hair metal,
            2 tone, a cappella, abstract hip-hop, acid, acid jazz,
            acid rock, acid house, acoustic guitar, acoustic rock, adult alternative,
            adult contemporary, alternative country, alternative folk,
            alternative metal, alternative pop, anti-folk, britpop,
            art rock, atmospheric, aussie hip-hop, avant-garde, ballads, baroque, beach,
            beats, bebop, big band, blaxploitation, blue-eyed soul, bluegrass, blues
            rock, boogie rock, boogie woogie, bossa nova, breakbeat, breaks, brit pop,
            brit rock, british invasion, broadway, bubblegum pop, cabaret, calypso, cha
            cha, choral, christian rock, classic country, classical guitar, club,
            college rock, composers, contemporary country, contemporary folk, country
            folk, country pop, country rock, crossover, dance pop, dancehall, dark
            ambient, darkwave, delta blues, dirty south, disco, doo wop, doom metal,
            downtempo, dream pop, drum and bass, dub, dub reggae, dubstep, east coast
            rap, easy listening, electric blues, electro, electro pop, elevator music,
            emo, emocore, ethnic, eurodance, europop, experimental, fingerstyle, folk
            jazz, folk pop, folk punk, folk rock, folksongs, free jazz, french rap,
            funk metal, funk rock, fusion, g-funk, gaelic, gangsta rap, garage,
            garage rock, glam rock, goa trance, gospel, gothic, gothic metal, gothic
            rock, gregorian, groove, guitar, happy hardcore, hard rock,
            hardcore, hardcore punk, hardcore rap, hardstyle, heavy metal, honky tonk,
            horror punk, house, humour, hymn, idm, indie folk, indie pop, indie rock,
            industrial, industrial metal, industrial rock, instrumental
            hip-hop, instrumental rock, j-rock, jangle pop, jazz fusion, jazz
            vocal, jungle, latin, latin jazz, latin pop, lounge, lovers rock, lullaby,
            madchester, mambo, medieval, melodic rock, minimal, modern country, modern
            rock, mood music, motown, neo-soul, new age, new romantic, new wave, noise,
            northern soul, nu-metal, old school rap, opera, orchestral, philly soul,
            piano, political reggae, polka, pop life, pop punk, pop rock, pop soul, post
            punk, post rock, power pop, progressive, psychedelic,
            psychedelic folk, psychedelic punk, psychedelic rock, psychobilly,
            psytrance, quiet storm, r&b, ragga, rap, rap metal, reggae pop,
            reggae rock, rock and roll, rock opera, rockabilly, rocksteady, roots, roots
            reggae, rumba, salsa, samba, screamo, shock rock, ska punk,
            smooth jazz, soft rock, southern rock, space rock, spoken word, standards,
            stoner rock, surf rock, swamp rock, swing, symphonic metal, symphonic rock,
            synth pop, tango, techno, teen pop, thrash metal, traditional country,
            traditional folk, tribal, turntablism, underground, underground
            hip-hop, underground rap, urban, vocal trance, waltz, west coast rap,
            western swing, world, world fusion, power metal, alternative punk,
            post punk, folktronica, glam, folk metal, viking metal, progressive metal,
            downbeat, groovesalad, post grunge, christian, classic metal, melodic metal,
            j-pop, j-rock, neoclassical, composer, symphonic, speed metal, post metal,
            blues rock, big beat, minimalism, contemporary classical"""
        WHITELIST = [i.strip() for i in txt.split(',')]
        WHITELIST_SET = set(WHITELIST)

        network = pylast.LastFMNetwork(
            api_key=KEY,
            api_secret=SECRET,
            username=username,
            password_hash=password_hash,
        )

        toptags = network.get_album(album.artist, album.title).get_top_tags(limit=6)
        filtered = [x for x in toptags if x in WHITELIST_SET]

        metadata['genre'] = "; ".join(filtered) if filtered else "unknown"
        pass

    api.register_album_metadata_processor(on_album_loaded)

