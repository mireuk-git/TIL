
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.StringTokenizer;

// https://acmicpc.net/problem/1080

public class p1080{
    public static boolean AequalsB(int[][] a, int[][] b){
        int n = a.length;
        int m = a[0].length;
        for (int i=0;i<n;i++){
            for (int j=0;j<m;j++){
                if (a[i][j] != b[i][j]) return false;
            }
        }
        return true;
    }
    public static void main(String[] args) throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        int n = Integer.parseInt(st.nextToken());
        int m = Integer.parseInt(st.nextToken());
        int[][] a = new int[n][m];
        for (int i=0;i<n;i++){
            String s = br.readLine();
            for (int j=0;j<m;j++){
                a[i][j] = (int)s.charAt(j);
            }
        }
        int[][] b = new int[n][m];
        for (int i=0;i<n;i++){
            String s = br.readLine();
            for (int j=0;j<m;j++){
                b[i][j] = (int)s.charAt(j);
            }
        }

        int count = 0;
        for (int i=0;i<n-2;i++){
            for (int j=0;j<m-2;j++){
                if (a[i][j]!=b[i][j]){
                    for (int x=i;x<=i+2;x++){
                        for (int y=j;y<=j+2;y++){
                            a[x][y] ^= 1;
                        }
                    }
                    count+=1;
                }
            }
        }

        if (!AequalsB(a,b)) count=-1;
        System.out.println(count);
    }
}