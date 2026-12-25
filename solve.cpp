// DP for least totient preimages l(2^X 3^Y), 0<=X<=240, 0<=Y<=160.
// Items are prime powers (items.txt); items of one prime are mutually
// exclusive (snapshot per group). Long-double log costs rank candidates;
// candidates within 1e-12 in log-cost of the incumbent are compared
// EXACTLY with a fixed-size 768-bit integer (l < 2^500 in this range).
// Float error bound: costs are correctly rounded long doubles (ulp at 340
// is 2^-55), a subset has <=400 items, so accumulated error < 2e-14 << 1e-12;
// no truly better candidate can be discarded by float ranking alone.
#include <bits/stdc++.h>
using namespace std;
const int XMAX=240,YMAX=160,LIMBS=12;
struct Big{ uint64_t w[LIMBS]={}; };
int cmpBig(const Big&a,const Big&b){for(int i=LIMBS-1;i>=0;i--){if(a.w[i]!=b.w[i])return a.w[i]<b.w[i]?-1:1;}return 0;}
Big mulBig(const Big&a,const Big&b){Big r;for(int i=0;i<LIMBS;i++)if(a.w[i]){unsigned __int128 carry=0;
  for(int j=0;j+i<LIMBS;j++){unsigned __int128 cur=(unsigned __int128)a.w[i]*b.w[j]+r.w[i+j]+carry;
    r.w[i+j]=(uint64_t)cur;carry=cur>>64;}
  if(carry){fprintf(stderr,"Big overflow\n");exit(1);}}return r;}
Big parseBig(const string&s){Big r;for(char ch:s){unsigned __int128 carry=ch-'0';
  for(int i=0;i<LIMBS;i++){unsigned __int128 cur=(unsigned __int128)r.w[i]*10+carry;r.w[i]=(uint64_t)cur;carry=cur>>64;}}return r;}
struct Item{int dx,dy,grp;long double cost;Big q;string label;};
struct Node{int item,parent;Big exact;};
int main(){
  vector<Item> items;ifstream in("items.txt");string cost,qs;
  Item it;while(in>>it.dx>>it.dy>>cost>>qs>>it.label>>it.grp){it.cost=strtold(cost.c_str(),nullptr);it.q=parseBig(qs);items.push_back(it);}
  cerr<<"items="<<items.size()<<"\n";
  const long double INF=1e300L;
  static long double best[XMAX+1][YMAX+1],snap_best[XMAX+1][YMAX+1];
  static int state_node[XMAX+1][YMAX+1],snap_node[XMAX+1][YMAX+1];
  vector<Node> arena;arena.reserve(2000000);
  Big one;one.w[0]=1;arena.push_back({-1,-1,one});
  for(int x=0;x<=XMAX;x++)for(int y=0;y<=YMAX;y++){best[x][y]=INF;state_node[x][y]=-1;}
  best[0][0]=0;state_node[0][0]=0;
  long long wins=0,exact_cmps=0;
  for(int idx=0;idx<(int)items.size();idx++){
    auto &im=items[idx];
    if(idx==0||items[idx-1].grp!=im.grp){memcpy(snap_best,best,sizeof(best));memcpy(snap_node,state_node,sizeof(state_node));}
    for(int x=XMAX;x>=im.dx;x--)for(int y=YMAX;y>=im.dy;y--){
      int px=x-im.dx,py=y-im.dy;
      if(snap_best[px][py]>=INF/2)continue;
      long double cand=snap_best[px][py]+im.cost;
      if(cand<best[x][y]-1e-12L){
        best[x][y]=cand;
        arena.push_back({idx,snap_node[px][py],mulBig(arena[snap_node[px][py]].exact,im.q)});
        state_node[x][y]=(int)arena.size()-1;wins++;
      }else if(cand<best[x][y]+1e-12L&&best[x][y]<INF/2){
        exact_cmps++;
        Big cand_n=mulBig(arena[snap_node[px][py]].exact,im.q);
        if(cmpBig(cand_n,arena[state_node[x][y]].exact)<0){
          best[x][y]=cand;arena.push_back({idx,snap_node[px][py],cand_n});
          state_node[x][y]=(int)arena.size()-1;wins++;}
      }
    }
  }
  ofstream ar("arena.txt");for(auto &nd:arena)ar<<nd.item<<" "<<nd.parent<<"\n";
  ofstream st("states.txt");char buf[64];
  for(int x=0;x<=XMAX;x++)for(int y=0;y<=YMAX;y++){snprintf(buf,sizeof buf,"%.18Lf",best[x][y]);
    st<<x<<" "<<y<<" "<<state_node[x][y]<<" "<<buf<<"\n";}
  ofstream ties("near_ties.txt");ties.close(); // exact compares done in DP
  cout<<"wins="<<wins<<" exact_cmps="<<exact_cmps<<" arena="<<arena.size()<<"\n";
  return 0;
}
