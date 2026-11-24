# A central common atom bounds the full binary complement current

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **BCS38**, version 1.
Status: proved finite-prior auxiliary estimate; independent audit
requested. This is an alternative to a sharper local tensor-factor
argument being investigated by `/root/challenge`. No native temporal
history or PDE counterexample is asserted.

## 1. Setup and result

Use the actual scalar QSE37 envelope, blob
`ffc8eb9089f566b50757e9585d72eb0c371b3139`, with p in (0,1/4],
m=2/p, k=p^(-alpha), 0<alpha<1, and c=(k+1)/k. Work in two
phase dimensions with Gamma=p I and physical direction L=e_1.
Let the rare atom be z_r=(0,b), b>0, of mass w=1/k. The common
atoms all lie on y=0, and include z_c=(0,0) of mass at least
u_*>0 independent of p. Other common atoms may lie anywhere on
that physical line; their total mass is 1-w. For the intended
four-atom application they are z_c and z_+=(a,0), z_-=(-a,0),
with fixed a>0 and fixed positive relative masses.

The scalar feature studied here is the BINARY COMPLEMENT: it is
zero at the rare source and identically zero along its physical
sheet for |h|<=R, and is one at all common sources and along the
entire common physical sheet. Every native receiver lies in [0,1].
Take R>=1. Outside the rare collar no receiving value is deleted.
The actual positive common source decisions are denoted t_j; the
rare source decision is exactly zero. The canonical receiver on
the common sheet has target one.

Let P_1 be this slot's complete physical current, including its
actual source material subtraction. Let q(z,h) be any even row
with 0<=q<=Q. Set beta=sigma/2, 0<sigma<2. Then, for all small p,

    |int sum_j w_j q(z_j,h) P_1(z_j,h) nu_sigma(dh)|
       <=C [ k^(sigma-2)
              +log(e k)^beta/(k^2 p^beta)
              +1/(k p^beta) ] + C R^(-sigma).       (B1)

The first two terms bound the sum of all COMMON sender currents.
The third bounds the rare sender's off-target observed-power
current. The tail term includes the true rare collar. If the
complement remains zero on the entire rare physical sheet, the
tail term is unnecessary.

In particular the right side excluding the declared physical tail
is o(k^beta) whenever

    alpha>beta/(1+beta).                             (B2)

The exponent condition is sufficient, not claimed necessary. It is
exactly compatible with the weighted-carrier amplitude-payment
range in WCC38. It does not prove any lower current comparison.

The common native energy is zero. The rare native energy satisfies
k E_1<=C R^(-sigma). A compactification of the common sheet at a
larger distance contributes its actual C k R_outer^(-sigma) tail;
it must be chosen and paid explicitly in an assembled example.

## 2. Uniform common-sheet source and receiver bracket

Write P_c for the Gaussian mixture of common sources, P=P_c+wK_r,
and A_1=sum_(common j) w_j t_j^m K_j. Put R_1=A_1/P,

    B(z)=K_(pI)(R_1^(p-1))(z),
    J(z)=K_(pI)(R_1^p)(z).

Let t_min and t_max be the minimum and maximum common source
decisions. Since the native target is one at every common source,
the scalar source stationarity is

    t_j+(B(z_j)/k)t_j^(m-1)=1.                       (B3)

The usual maximum principle gives t_max<=1/c. For every receiving
center (x,0), the central common Gaussian provides

    P_c(y)>=u_* K_c(y),
    K_r(y)/K_c(y)=exp[b y_2/p-b^2/(2p)].

Since A_1>=t_min^m P_c and p-1<0,

    B((x,0))<=t_min^(2-m)
                 E_(N((x,0),pI))(1+wK_r/P_c)^(1-p)
             <=t_min^(2-m)(1+C/k).                 (B4)

Indeed (1+u)^(1-p)<=1+u^(1-p), while the exact transverse
Gaussian moment is

    E_(N((x,0),pI))(wK_r/(u_*K_c))^(1-p)
       =(w/u_*)^(1-p) exp[-(1-p)b^2/2]
       <=C/k.                                      (B5)

This is uniform in the ENTIRE unbounded common physical sheet.
The last inequality uses k=p^(-alpha), so k^p stays bounded.

At a common source attaining t_min, (B3)--(B4) give

    1<=t_min[c+C/k^2],
    ell_k:=1/(c+C/k^2)<=t_min<=t_max<=1/c.           (B6)

Also R_1<=t_max^m, so B>=t_max^(2-m). Comparing the increasing
canonical equation x+(B/k)x^(m-1)=1 at ell_k and 1/c gives

    ell_k<=t((x,0))<=1/c,  for every x in R.         (B7)

For the lower comparison, ell_k<=t_min makes
t_min^(2-m)ell_k^(m-1)<=ell_k. Thus (B4) at x=ell_k
makes the left side at most ell_k[c+C/k^2]=1.
No new source optimization is performed at a receiver.

## 3. A Gaussian logarithmic-range derivative estimate

We record the elementary estimate used for the singular small marks.
Suppose B(x)>0 is the restriction to a line of the Gaussian
convolution of a nonnegative function at variance p. Suppose its
logarithmic oscillation on that ENTIRE line is at most L. Then

    |(log B)'|^2<=2L/p,
    -1/p<=(log B)''<=C(L+1)/p.                       (B8)

For the first inequality, the Gaussian conditional variance formula
gives (log B)''>=-1/p. Taylor's lower bound at any displacement h,
followed by optimization at h=p(log B)', implies
p|(log B)'|^2/2<=sup log B-log B<=L.

For the upper bound define the tilted probability
rho_x(dy)=K_(pI)(y-(x,0))F(y)dy/B(x), where B=K F.
The exact translation identity gives

    E_(rho_x) exp[t(Y_1-x)/p]
        =exp[t^2/(2p)] B(x+t)/B(x)
        <=exp[L+t^2/(2p)].                          (B9)

Chernoff's inequality with t=+/-r implies
rho_x(|Y_1-x|>=r)<=2 exp[L-r^2/(2p)]. Splitting its
second-moment tail integral at r=sqrt(2p(L+1)) yields
E_(rho_x)|Y_1-x|^2<=C p(L+1). The variance identity
(log B)''=Var_(rho_x)(Y_1)/p^2-1/p proves B8.
This argument does not bound an unscaled B derivative by its
possibly enormous constant size.

In the present problem B4 and its lower counterpart imply

    osc_(x in R) log B((x,0))
       <=(m-2)log(t_max/t_min)+log(1+C/k)
       <=C[(p k^2)^(-1)+k^(-1)]=:L_k.              (B10)

Consequently B8 applies even when p k^2 is small and this
logarithmic oscillation itself grows.

## 4. The common-sheet nonlinear receiving term

The exact stationarity form of the scalar raw test is

    Psi_1=c[(1-p)J+H(t)],
    H(t)=k[p t(1-t)+(1-t)^2].                       (B11)

Along the common physical sheet its native value is identically
one, so its complete current is precisely Delta Psi_1. In the
bracket B7, 1-t is comparable to 1/k. Direct differentiation gives

    H'(t)=-kp-2k(1-p)(1-t),
    |H'(t)|<=C, H''(t)=2k(1-p),                     (B12)

because pk<=1 for small p. In particular
osc H(t((x,0)))<=C/k^2. The near-one bracket is essential in B12.

Let ell=(log B)' and

    q(t)=t(1-t)/[t+(m-1)(1-t)].

Implicit differentiation of the canonical equation gives
t'=-q(t)ell and t''=q'(t)q(t)ell^2-q(t)ell'.
In B7 one has

    0<=q(t)<=Cp,
    |q'(t)|<=C(p+p^2 k^2).                          (B13)

To check the second bound, the numerator of q' is
(m-1)(1-t)^2-t^2, of magnitude at most C[(p k^2)^(-1)+1],
while its denominator [t+(m-1)(1-t)]^2 is at least
c/(p^2 k^2). Equations B8--B10 and pk<=1 now yield

    |t'|<=C/k,
    |t''|<=C[1+(p k^2)^(-1)],
    |(H(t))''|<=C[1+(p k^2)^(-1)].                 (B14)

Thus for every common source the absolute paired H increment is
bounded by

    C min(k^(-2), [1+(p k^2)^(-1)]h^2).             (B15)

The full stable integral of min(A,Bh^2) is
C_sigma A^(1-beta) B^beta. Applying this identity to B15 gives

    C[k^(sigma-2)+1/(k^2 p^beta)].                  (B16)

The true receiving source is used throughout, including large marks.

## 5. The common-sheet observed-power term

The positive deficit F=t_max^2-R_1^p lies in [0,1]. Let
D(x)=K_(pI)F((x,0))=t_max^2-J((x,0)). Since
R_1^p>=t_min^2(P_c/P)^p>=t_min^2(P_c/P),

    0<=D(x)<=t_max^2-t_min^2
                   +E_(N((x,0),pI))[wK_r/P]
              <=C/k^2+C exp(-c_b/p)<=C'/k^2.        (B17)

For the exponential term, use P>=P_c>=u_*K_c and
min(wK_r/P_c,1)<=sqrt(wK_r/(u_*K_c)); its exact
Gaussian expectation is sqrt(w/u_*)exp[-b^2/(8p)],
uniformly in x. The final inequality holds for all small p.

For any random variable 0<=F<=1 under a standard Gaussian and
E F<=A<=1/2, elementary Gaussian tail splitting gives
E[(1+X_1^2)F]<=C A log(e/A). Taking two derivatives on the
outer Gaussian therefore gives, with A=C'/k^2,

    |J''((x,0))|<=C log(e k)/(p k^2).               (B18)

The same derivation permits F to depend on both Gaussian coordinates;
only the marginal Gaussian tail of X_1 is used. Equations B17--B18
bound every paired common J increment by

    C min(k^(-2), h^2 log(e k)/(p k^2)).             (B19)

Its full stable integral is at most
C log(e k)^beta/(k^2 p^beta). Together with B16 this proves the
first two terms of B1 for all common sources and every even bounded
row. There is no discarded rough-row sign: an absolute pointwise
paired bound is being integrated.

## 6. The rare off-target sender and physical tails

At the rare source this slot has native value zero and source
decision zero. On its true receiving collar |h|<=R the same is
true. Its complete current there is just

    c(1-p)[J(z_r+hL)-J(z_r)].                        (B20)

The bounded output 0<=R_1^p<=1 gives |J|<=1 and a Gaussian
second-derivative bound |D_x^2 J|<=C/p at every center.
Thus the rare paired contribution, after multiplication by its
actual source mass 1/k, is bounded by

    (C/k) min(h^2/p,1).                              (B21)

Its full stable integral is at most C/(k p^beta). On the actual
far rare receivers, the native target and canonical source are
in [0,1], and the exact raw test is bounded by Ck. Its old source
material price is zero. Multiplication by the rare mass 1/k and
integration over |h|>R therefore adds at most C R^(-sigma).
The same mass cancellation gives k E_1<=C R^(-sigma).
This proves B1 with all tails retained.

Finally, divide B1 by k^beta. The three displayed ratios are
k^(beta-2), p^(-beta)k^(-2-beta)log(e k)^beta and
p^(-beta)k^(-1-beta). The first tends to zero, and B2 makes
the other two tend to zero. R can be fixed or increased after p
depending on the assembled comparison; no tail is identified with
zero merely by taking an idealized native sheet.

## 7. What this does and does not settle

The central atom blocks the complementary response without removing
the physical score supplied by off-center common atoms to the rare
original color. BCS38 estimates only the complement; the rare
color's Fisher and complete current must be proved on the exact
same four-atom prior before a static comparison is rejected.

This lemma does not rely on a freely chosen receiving amplitude,
a passive evolving carrier, or a periodic observer. It applies to
the literal finite Euclidean Gaussian mixture and the actual QSE
source minimizer. It does not construct a feasible native history.
