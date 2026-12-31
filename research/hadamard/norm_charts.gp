\\ Exact tests for all placements of a zero projective coordinate.
default(recover,0)
read("norm_tower.gp");
chartTests()={
 my(C=bnfinit(x^2-2),t=Mod(x,C.pol),count=0);
 for(j=1,6,
    my(order=numtoperm(3,j-1));
    for(k=1,3,
       my(P=vecextract([[1,1,0],[2,3,0],[1,t,0]][k],order));
       my(d=vecextract([[1,-1,-1],[9,-4,7],[2,-1,5]][k],order));
       ensure(dotQ(d,P,P)==0);
       for(i=1,2,
          my(Q=if(i==1,redCon(C,P,d,2),redbal(C,P,d)));
          ensure(Q!=0 && dotQ(d,Q,Q)==0);
          count++
       )
    )
 );
 print("Verified ",count," projective reductions")
};
chartTests();
quit;
