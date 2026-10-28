# Monotone velocity graphs on arbitrary Borel carriers in every dimension

Date: 2026-10-28. Author: /root/counterexample_probe. Status: complete
auxiliary extension argument; independent audit requested. This note extends
MGE6 of `label_rigidity_monotone_graph_exclusion.md` from scalar to vector
velocity. It assumes the actual-law theorem MGE1--5, whose separate audit is
`counterexample_probe_monotone_graph_audit.md`.

## MEX1. Bounded monotone data admit a finite Borel full-domain extension

Let D be a Borel subset of R^d, and let a:D->R^d be Borel, with

    |x|<=B, |a(x)|<=C for x in D,
    (a(x)-a(y)).(x-y)>=0 for x,y in D.                   (MEX1.1)

Then there is a finite Borel monotone map A:R^d->R^d agreeing with a
on D. The empty case is immediate. No continuity of a or closedness of D
is required.

Set R0=2(B+C+1). Adjoin to the graph of a all pairs (y,y) with
|y|>=R0. The resulting relation is monotone: the only new cross-pair
check is

    (y-a(x)).(y-x)
       >= |y|^2-(B+C)|y|-BC >=0.

By Zorn's lemma, extend this relation to a maximal monotone relation G
in R^d x R^d. This use of maximality is algebraic; no maximal-monotone
operator existence or selection theorem is being imported.

Fix any x in R^d. To append a pair (x,u), the required halfspace
inequalities are

    u.(x-y) >= v.(x-y),            (y,v) in G.            (MEX1.2)

Every finite collection is feasible. Indeed the finite Farkas criterion
for inequalities u.a_i>=b_i says that infeasibility would give numbers
alpha_i>=0 with sum alpha_i a_i=0 but sum alpha_i b_i>0. Here
a_i=x-y_i and b_i=v_i.(x-y_i). If S=sum alpha_i>0, the first identity
implies x=(sum alpha_i y_i)/S, and monotonicity gives

    sum_i alpha_i v_i.(x-y_i)
      = -(1/(2S)) sum_(i,j) alpha_i alpha_j
                           (v_i-v_j).(y_i-y_j) <=0.     (MEX1.3)

The case S=0 has all coefficients zero. Thus Farkas yields feasibility.

To pass from finite to all constraints, choose r>|x|+R0 and include the
2d outer-identity pairs (x+r e_i,x+r e_i),
(x-r e_i,x-r e_i). Their inequalities constrain every feasible u to

    x_i-r <= u_i <= x_i+r,             i=1,...,d.

All remaining inequalities are closed halfspaces. Finite feasibility,
including these guards, gives the finite-intersection property inside
that compact cube. Hence (MEX1.2) has a solution u for every x.
Appending it preserves monotonicity, so maximality implies (x,u) in G.
In particular G has the whole space as its domain.

Maximality also implies that G is closed: a limit of its pairs is
monotonically related to every pair in G and hence can be appended.
More precisely, each fiber G_x is exactly the intersection of the
halfspaces in (MEX1.2), since every monotonically related pair belongs
to G. Thus G_x is nonempty, closed, and convex. The outer guards make
each fiber compact. They give local boundedness too: for |x|<=R, the
same r>R+R0 works and bounds every u in G_x uniformly.

Here is an explicit Borel selector, to avoid an unproved measurability
step. Let s(x) be the unique minimum-norm member of G_x, and set
m(x)=|s(x)|^2. Closedness and local boundedness show that m is lower
semicontinuous: along x_n->x, a subsequence of minimizers realizing the
finite liminf has a convergent subsequence with limit in G_x. The same
argument shows that dist(q,G_x) is lower semicontinuous for each fixed
q in R^d. Enumerate the rational vectors q_j. For each positive integer
n choose the first q_j satisfying

    dist(q_j,G_x)<1/n,     |q_j|^2<m(x)+1/n.

Such a rational vector exists by density. These inequalities are Borel,
so the selected q_n(x) is Borel. At each fixed x the sequence is bounded;
every cluster point belongs to G_x and minimizes norm. Uniqueness of
the minimizer implies q_n(x)->s(x). Consequently s is Borel.

Finally define A=a on D and A=s outside D. This is a finite Borel map.
Every one of its pairs belongs to the same monotone relation G, so it
is monotone and agrees with the prescribed data. This proves MEX1.

## MEX2. Arbitrary-carrier actual terminal graph exclusion

Assume the actual conservative kinetic law and stable ellipticity of
MGE1. Fix a deterministic t>0, a Borel set D subset R^d, and a finite
Borel map b:D->R^d. Suppose one of the two bounds

    (b(x)-b(y)).(x-y)>=-L|x-y|^2,
    (b(x)-b(y)).(x-y)<= L|x-y|^2                         (MEX2.1)

holds for every x,y in D, with a finite L>=0. Then

    P(X_t in D, V_t=b(X_t))=0.                          (MEX2.2)

For the lower sign, truncate to
D_B={x in D:|x|<=B,|b(x)|<=B}, B a positive integer. On this Borel set,
a(x)=b(x)+Lx is monotone and bounded by C=B(1+L). MEX1 gives a full-
domain finite Borel monotone extension A. The map b_tilde(x)=A(x)-Lx
satisfies the lower bound everywhere and agrees with b on D_B. MGE1
therefore excludes the original graph event on D_B. Countable union
over B gives (MEX2.2). For the upper sign, apply MEX1 to
a(x)=-b(x)+Lx and set b_tilde(x)=Lx-A(x), then use MGE5.

A countable union of graph pieces with their own finite one-sided
constants is also avoided. When D and b depend jointly Borel-measurably
on time, perform the construction separately at each fixed time. No
joint measurability of the extensions is needed or claimed: the
original graph event is measurable, has probability zero at each
applicable frozen time, and can be integrated by Tonelli. Consequently
the corresponding occupation is zero when the assumptions hold at
almost every time.

## MEX3. Scope of the extension

MEX2 removes the spatial-domain restriction for FULL velocity graphs in
every dimension. It makes no assertion that a general singular kinetic
carrier has a one-sided graph decomposition. In fact the inherited
`convex_osl_geometry_obstruction.md` supplies a wholly singular free-
transport moment system with a positive semidefinite convex Hessian,
monokinetic conditional velocities almost everywhere, and zero mass on
every countable family of either-sign one-sided graph pieces. Positive
stable collisions are missing there, so it does not contradict MEX2;
it does refute deriving the needed geometry from those moment and
convexity properties alone.

This note also does NOT preserve the range of a projection when extending
projection-valued data. Any projected-velocity variant needs its own
range-preserving extension argument or an independent proof.
