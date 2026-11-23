# Critical Gaussian scaling: a full-mark two-atom power current

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **CGT37**.
Status: proved scoped two-atom, equal-height asymptotic of the complete
paired scalar lower current and literal capped copy. Independent audit
requested. Unequal heights and a whole native history remain open.

## 1. Exact scope and the added baseline resource

Use IPF35 and its matching audit, exact
`70e26e371c0f9e102cdb6995ff78046a0bc8a26f` and
`e6c6f608ad3b0cdbf485434f654274cbfa738f37`; PCD37, exact
`2e21ffa379a03cbac562fd8ce7ea21861bb73f5a`; and the fixed-power
baseline ledger in IPJ37, exact
`dbab1a19e0c740898338632ca84c38be0a37c33e`.
The full texts were read. The extra baseline below is an analysis
resource, not an assertion of optimality for a different objective.

Fix r>=2, ell>=1, c=r+ell, k=r+ell/p, and p down to zero.
Let the prior be two equal-mass atoms z_0,z_1 with equal velocity
and nonzero spatial displacement Delta=z_1-z_0. At each atom the
own field u_i has the SAME value u in (0,1], and the other field
is zero. Receivers are arbitrary true cap receivers in [0,1].
Their original all-mark source inequality is the one used in IPF.

Let 0<a_row<=q<=b_row and 0<delta<=a_row. The actual even row may
depend on the source, mark and p. Choose once and for all

    M_r>=2 b_row/delta,

and analyze N_p+M_r U_r, where U_r=int(u_0^r+u_1^r)dmu.
This adds BOTH the convex r-power births and their positive
paired delta J source. On a native history the two signs and
full curvature of M_r U_r have a paid O(M_r/H) ledger. No such
native history is constructed in this two-atom statement.

Use the physical-coordinate Gaussian covariance

    Gamma_p=p Gamma_0,       Gamma_0>0,
    Lw=(0,w),
    A=Delta^T Gamma_0^(-1)Delta>0,
    b=L^T Gamma_0^(-1)Delta,
    E=exp(-A/2),       A_0=1+E.                      (G1)

The letter b in G1 is a vector, not the row upper endpoint.
If b=0 the copy in question is zero and the positive comparison
below has zero right side. The substantive case is b!=0.

The stable normalization is int(1-cos(xi.w))nu(dw)=|xi|^sigma,
0<sigma<2. Its Gaussian variance measure is
nu_beta(ds)=beta/Gamma(1-beta) s^(-1-beta)ds, beta=sigma/2.

## 2. Exact actual-posterior formulas

At an own source shifted by Lw, its posterior log odds X have
the Gaussian law

    X~N((A/2+b.w)/p,A/p),

up to the harmless reflection for the other source. Let alpha=1-p.
After factoring u^(c-r) out of the IPF backprojections, write

    a_p(w)=(1-p) E[logistic(X)^p+logistic(-X)^p],
    B_p(w)=p E(1+exp(-X))^alpha.                    (G2)

These are the literal base and colored backprojections of the
two-atom prior. Define the fixed added base in the same units by

    D=M_r u^(r-c)>=M_r,
    P_p=r[a_p(0)+D]+k B_p(0),
    eta=delta/q.

For one paired mark, let m_p(w;eta) be the minimum over
0<=s_+,s_-<=U=1/u of

    [a_p(w)+D]s_+^r+[a_p(-w)+D]s_-^r
       +B_p(w)s_+^k+B_p(-w)s_-^k
       -2[a_p(0)+D+B_p(0)]
       -P_p(s_++s_--2)+eta P_p|s_++s_--2|.          (G3)

The actual source-completed physical current of N_p+M_r U_r is
at least the integral of q u^c m_p/2, with the usual scalar source
debit kept separately. Positive other-color births are retained
in the true current and may be omitted from this lower bound.
No frozen positive Euler current is subtracted on the full tail.

## 3. A uniform all-shift estimate for the colored Euler

For every alpha in (0,1) and t>=0,

    0<=1+t^alpha-(1+t)^alpha<=min(1,t^alpha)<=t^(alpha/2).

If X~N(mu,v), put z=E exp(-alpha X). Then

    E exp(-alpha X/2)=sqrt(z) exp(-alpha^2 v/8),

so the preceding inequality proves, UNIFORMLY in the mean mu,

    (1-epsilon_p)(1+z)<=E(1+exp(-X))^alpha<=1+z,
    epsilon_p=(1/2)exp(-alpha^2 A/(8p)).             (G4)

In G2, z=z_p exp(-alpha b.w/p), with
`z_p=exp(-alpha A/2)<=1`. In particular B_p(0)/p tends to
1+E, and k B_p(0) tends to ell(1+E).

G4 is important on the FULL receiving tail. One side of the
colored Euler cannot decay exponentially to zero: B_p(w)>=p
exactly. A pure two-sided exponential model would miss that
floor and can incorrectly predict an equal-height receiver
increasing without limit. Unequal source heights need a different
calculation and are not covered by this floor normalization.

For the base, directly from G2,

    a_p(w)->a_infinity(w)=1+exp(-|A/2+b.w|).         (G5)

The convergence is uniform in w. Indeed the expression inside
the expectation differs by O(p) from 1+exp(-p|X|), and pX has
variance Ap. Lipschitz continuity of exp(-|.|) then gives an
O(sqrt(p)) bound. Near w=0, a_p has uniformly bounded first and
second derivatives along L. To see this, restrict |b.w|<A/4:
on the positive-log-odds region the scaled function and its first
two derivatives are uniformly bounded and converge to 1+exp(-x).
The remaining Gaussian region has probability exp(-c_A/p);
differentiating its Gaussian convolution costs only fixed powers
of 1/p. A smooth separating cutoff makes this argument literal.

## 4. The full paired minimum has an integrable uniform lower bound

The colored function w->B_p(w) is log-convex. This follows because
log[(1+exp(-x))^alpha] is convex and Gaussian averaging preserves
log-convexity by Holder. Also

    |grad_w log B_p(w)|<=alpha |b|/p,
    B_p(0)<=2p.                                      (G6)

For any two positive colored coefficients B_+,B_-, and any
fixed mean m=(s_++s_-)/2, the pure k-power minimum is

    2m^k sqrt(B_+B_-)
        cosh(zeta/(k-1))^(-(k-1)),
    zeta=(1/2)log(B_+/B_-).

The true individual caps only increase this minimum. By G6,
sqrt(B_p(w)B_p(-w))>=B_p(0). Using log cosh x<=x^2/2 gives
the lower comparison 2B_eff m^k, where

    B_eff=B_p(0) exp[-zeta^2/(2(k-1))].

Minimize the remaining colored tangent expression over all m>=0.
The exact lower bound is

    -2(k-1)B_p(0)
             {exp[zeta^2/(2(k-1)^2)]-1}.             (G7)

The paired delta J term is nonnegative and need not be spent in
this lower-bound step. Since k is of order 1/p, G6--G7 bound
the colored completed contribution below by -C|w|^2 for |w|<=1,
uniformly for small p. This controls all mean branches, not only
the central face. The numerical radius one can be replaced by
any fixed small radius depending on the fixed Gaussian data.

The constant sending base a_p(0)+D leaves its full convex r-power
Bregman term. The remaining base increments obey

    delta a_+ s_+^r+delta a_- s_-^r
      =delta^2 a_p+
          delta a_+(s_+^r-1)+delta a_-(s_-^r-1).

On the TRUE compact interval [0,U], the r-power Bregman term
controls (s-1)^2. Absorbing the last two cross terms into half
that birth costs C[(delta a_+)^2+(delta a_-)^2]. The uniform
C2 bound near zero from G5 therefore costs only C|w|^2.
On |w| bounded away from zero, all receiving terms in G3 are
nonnegative and the bounded sending price and true cap give a
uniform constant lower bound. Consequently

    m_p(w;eta)>=-C min(|w|^2,1),                    (G8)

uniformly for eta in [delta/b_row,delta/a_row]. Constants here
may depend on the fixed u, Gamma_0 and separation. G8 is the
needed full-stable domination of the NEGATIVE part; no bound
on a separately divergent positive Euler tail is used.

## 5. The critical-scale hard receiver limit

Fix w with t=|b.w|. Formula G4 shows that in the p-to-zero limit
one colored receiving term has the hard upper threshold s<=1,
and the other has threshold s<=exp(-t/ell). Above the threshold
its k-power term tends to infinity; at or below it that term
tends to zero. The individual true cap U>=1 does not enlarge
either threshold. Thus the minima in G3 converge to the minimum
of the limiting base/tangent expression on

    0<=s_+<=1,       0<=s_-<=y:=exp(-t/ell),         (G9)

after reflection if needed. This compact-domain assertion follows
also directly by taking minimizer subsequences and using the
exponential bounds G4; the threshold endpoints themselves are
valid recovery points. It is uniform in the compact eta interval.

Write a_+=1+E exp(-t) and a_-=1+exp(-|A/2-t|).
The limiting sending price is P=rD+cA_0. Since D>=2/eta,

    (1+eta)P>=r(D+2)>=r(D+a_+),r(D+a_-).

The limiting expression on G9 is decreasing in each receiver.
Its exact minimizer is therefore s_+=1, s_-=y. The limit is

    m_infinity(w;eta)=(a_++D)+(a_-+D)y^r
         -2(A_0+D)+(1+eta)(rD+cA_0)(1-y).            (G10)

This includes the FULL source price of the added M_r U_r.
Adding only its convex birth would not give the same formula.

Since a_->=1+E exp(-t)=1+E y^ell, convexity of the fixed powers
r,ell,c on [0,1] gives the explicit positive lower bound

    m_infinity(w;eta)
       >=[ell(1-E)+eta(rD+cA_0)](1-y)>=0.            (G11)

For example, the D part uses y^r-1>=-r(1-y); the non-E part
leaves ell(1-y); and the E part uses
y^ell+y^c-2>=-(ell+c)(1-y). These are exactly the terms in G11.

G8 and Fatou now justify the FULL physical stable limit, even
for measurable q_p in the fixed row box. Using just the annulus
ell<=|b.w|<=2ell in G11 gives a structural constant c_sigma>0
such that

    liminf Physical_completed(N_p+M_r U_r)
        >=c_sigma delta r M_r u^r ell^(-sigma)|b|^sigma. (G12)

The fixed two source atoms have total mass one. This lower bound
is a statement about their actual paired-source lower current.
It is not a transition or communication theorem.

## 6. The matching whole capped copy at intensity p^(sigma/2)

Use observer intensity c_0 p^beta. Either fix a physical literal
cap B>0, or use the exact scaled cap B_p=p B_* with B_*>0 fixed,
as in a scaled capped observer. In the whole-copy integral set
s=p v. The receiving covariance is respectively
p[Gamma_0+2(v wedge B/p)LL^T] or
p[Gamma_0+2(v wedge B_*)LL^T]. For the uncapped argument define

    A(v)=Delta^T[Gamma_0+2vLL^T]^(-1)Delta.

The actual two-atom observed value has the critical limit

    N_p(p[Gamma_0+2vLL^T])/u^c ->1+exp(-A(v)/2).     (G13)

This is Gaussian concentration of p times the posterior log odds;
it is not the fixed-covariance Taylor expansion of PRL37.
The full copy therefore converges to

    c_0 u^c int_0^infinity
         [exp(-A(v wedge B_*)/2)-exp(-A/2)]nu_beta(dv), (G14)

where B_*=infinity denotes the fixed-physical-cap limit.

For the small-v passage, the exact Gaussian entropy derivative
has prefactor p^2 after this covariance rescaling. The two-atom
log-posterior gradient is bounded by C/p, uniformly on 0<=v<=1.
Thus the derivative is bounded independently of p. For v>=1 use
0<=N_p/u^c<=2. This proves domination by C min(v,1). For a fixed
physical cap, the tail beyond B/p has vanishing total measure.
For an exactly scaled cap the tail above B_* remains literally
in G14. Both versions include the entire actual capped operation
and its changed optimum once.

The matrix rank-update formula gives

    0<=A-A(v)
       =2v b^T[I+2v L^T Gamma_0^(-1)L]^(-1)b
       <=2v |b|^2.

Hence the integral in G14 is at most C_sigma |b|^sigma, using
|exp(-x)-exp(-y)|<=min(|x-y|,1). Comparing with G12, a sufficiently
small fixed c_0 depending only on the displayed row/power constants
leaves a strictly positive limiting completed current after copy
when b!=0. The scalar source and the subtracted baseline ledgers
must still be paid if this slice is used inside a native argument.

## 7. What has and has not been proved

This proves that a true all-mark, critical-scale two-atom test is
compatible with copy intensity of order p^(sigma/2), and explains
the role of the actual posterior floor and the full added-base
source price. It strengthens the small-amplitude diagnostic by
keeping finite posterior contrast, all receiving marks and the
shrinking covariance together.

It is limited to equal source heights and two source atoms. The
full native law has a non-atomic evolving prior and unequal own
heights. Its Euler floor can be exponentially different relative
to a low sending height; the calculation above does not transfer
to that case. Nor does it construct an optimizer for a different
objective, move a covariance-dependent row inside an average, or
prove an unregularized RTO limiting law. A complete native current
estimate still has to address those exact obligations.
