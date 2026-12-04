import java.io.IOException;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.LongWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Mapper;

public class HashtagMapper
        extends Mapper<LongWritable, Text, Text, IntWritable> {

    private static final Pattern PATTERN =
            Pattern.compile("#\\w+");

    private final Text hashtag = new Text();
    private static final IntWritable ONE = new IntWritable(1);

    @Override
    protected void map(LongWritable key, Text value, Context context)
            throws IOException, InterruptedException {

        Matcher matcher = PATTERN.matcher(value.toString());

        while (matcher.find()) {
            hashtag.set(matcher.group().toLowerCase(Locale.ROOT));
            context.write(hashtag, ONE);
        }
    }
}
