# A positive near-parallel complement has only a small full stable current

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **NPC38**, version 1.
Status: proved static two-source estimate; independent audit requested.
This note supplies the positive-complement estimate for a test of the
proposed enhanced square-partition reserve. No actual native history
or PDE counterexample is asserted.

## 1. Configuration and conclusions

Use QSE37, exact source blob
`ffc8eb9089f566b50757e9585d72eb0c371b3139`, on one finite prior.
Fix a unit physical direction L in phase space and a displacement a
with a.L nonzero and a nonzero perpendicular component. The original
sources z_0=0 and z_1=a lie on distinct parallel physical sheets.
Let

    Gamma=p I,  0<p<=1/4,  k=p^(-a0),  0<a0<1,
    w_0=1/k,  w_1=1-1/k,  mu=w_0 delta_0+w_1 delta_a,
    c=(k+1)/k,  m=2/p.

We restrict to sufficiently small p that k>=2. Let delta=delta(p)>0
with delta^2 tending to zero, and set d=sqrt(1-delta^2). Fix a smooth
phase cutoff chi in [0,1], equal to one on the rare physical sheet
for |h|<=R, zero there for |h|>=2R, and identically zero on the
common physical sheet. Here R>=2 is fixed initially. Define the
two original features globally by

    b_0=delta chi,       b_1=sqrt(1-b_0^2).           (1)

Thus b_0^2+b_1^2=1 at every phase. The primary feature b_0 has a
true zero collar. The positive complement b_1 equals one outside
that collar and satisfies d<=b_1<=1 everywhere. It is not compactly
supported; simultaneous compact support would contradict the exact
partition condition.

Let s be the actual QSE optimized source for the complement b_1,
with its canonical continuation at every physical receiver. Write
P_comp for its complete physical current, including the original
material subtraction. For any even physical row 0<=q<=b, and any
fixed stable order 0<sigma<2,

    |int mu(dz)int q(z,h)P_comp(z,hL)nu_sigma(dh)|
      <=C[delta^2+k delta^4]+C exp(-c1/p),             (2)

where the integral is the paired/PV current. The constants are
uniform in small p; they may depend on a,L,a0,sigma,b and the
fixed plateau geometry. Every physical tail is retained.

The actual complement native energy satisfies

    k int mu(dz)int q(z,h)|b_1(z+hL)-b_1(z)|^2nu_sigma(dh)
                                      <=C delta^4 R^(-sigma). (3)

For a centered Gaussian physical mark W with variance B/k, where
B>0 is fixed, the corresponding complete Gaussian current obeys

    |E_W int P_comp(z,LW)mu(dz)|
      <=C exp(-c1/p)
        +C[delta^2+k delta^4]exp(-c2 k).              (4)

The same holds for uniformly bounded even row weights. The complement's
literal copy Fisher is exponentially small:

    V_comp<=C exp(-c3/p).                             (5)

Bounds (2)--(5) concern the complete optimized complement, not a
freely prescribed receiving source.

## 2. Minimum and maximum principles for a strictly positive slot

At the two source atoms let s_j=s(z_j). Both are positive since
b_1(z_j)>=d>0. Let s_min=min_j s_j and s_max=max_j s_j. For

    K_j(y)=K_(pI)(y-z_j), P=sum_j w_j K_j,
    A=sum_j w_j s_j^m K_j, R_obs=A/P,
    B=K_(pI)*(R_obs^(p-1)), J=K_(pI)*(R_obs^p),

the output decision f=R_obs^(1/m) lies in [s_min,s_max]. As m>2,

    s_max^(2-m)<=B(z)<=s_min^(2-m)                    (6)

at every phase. At a source attaining the minimum, stationarity gives

    b_1(z_j)=s_min+(B(z_j)/k)s_min^(m-1)<=c s_min.

The corresponding maximum inequality is b_1(z_j)>=c s_max.
Consequently

    d/c<=s_min<=s_max<=1/c.                           (7)

These bounds also hold for the canonical source at every receiver:
the scalar map x+(B(z)/k)x^(m-1) is increasing; by (6)--(7) it is
at most d at x=d/c and at least one at x=1/c. Since d<=b_1(z)<=1,
its inverse lies in [d/c,1/c]. This step uses the true positive
complement at all receivers, including the far region where it is one.

## 3. Uniform global size of the completed receiver

Put e=1-d, so e<=delta^2 and e is comparable to delta^2 for small
delta. The canonical receiver has

    s=1/c+O(e),       b_1=1+O(e),
    r=b_1-s=1/(k+1)+O(e),
    J=1/c^2+O(e).                                    (8)

All O constants here are absolute, uniformly over the entire phase
space. The exact raw Euler test is

    Psi=c[(1-p)J+p k s r+k r^2],
    pi_eff=2c k r.                                   (9)

The constant reference b_1=1, s=1/c, J=1/c^2 has Psi=1.
Expanding (9) around that reference and using (8) yields

    |Psi-1|<=C[e+pke+k e^2],
    |pi_eff|<=C(1+k e).                              (10)

In particular, because pk<=1 and |b_1'-b_1|<=e,

    |P_comp(z,hL)|
      =|Psi'-Psi-pi_eff(z)(b_1'-b_1)|
      <=C[e+k e^2]                                  (11)

at every physical mark, including all true far receivers. This global
size estimate alone cannot be integrated through zero stable marks;
the fixed local plateau is treated next.

## 4. Own-source dominance in a fixed physical neighborhood

Choose h0>0 smaller than R/2 and so small that
|a.L|h0<=|a|^2/8. At either source j let l denote the other source.
Write

    alpha(y)=(w_l/w_j) K_l(y)/K_j(y),
    beta=(s_l/s_j)^m.

The exact ratio identity is

    R_obs(y)/s_j^m=(1+alpha(y)beta)/(1+alpha(y)).       (12)

By (7), |log beta|<=m|log d|<=C delta^2/p. For either exponent
r=p or r=p-1, elementary differentiation in alpha on [0,1], and
the range between 1 and beta on [1,infinity), give

    |[(1+alpha beta)/(1+alpha)]^r-1|
               <=C exp(C delta^2/p) min(alpha,1).    (13)

No bound on a pointwise shifted likelihood ratio is assumed.

For Y=z_j+hL+sqrt(p)X with X a standard phase Gaussian,
log alpha(Y) is the affine Gaussian expression

    log(w_l/w_j)-|a|^2/(2p)
              +(z_l-z_j).L h/p+(z_l-z_j).X/sqrt(p).

The inequality min(alpha,1)<=alpha^(1/2) and the exact exponential
moment therefore imply, uniformly for |h|<=h0,

    E min(alpha(Y),1)
       <=sqrt(w_l/w_j)
          exp[-|a|^2/(8p)+(z_l-z_j).L h/(2p)]
       <=sqrt(w_l/w_j) exp[-|a|^2/(16p)].             (14)

The weight ratio is polynomial in 1/p. Since delta^2 tends to zero,
the exp(C delta^2/p) factor in (13) is absorbed into a fixed fraction
of the strictly negative geometric exponent in (14).

Derivatives of order r0=1,2 in the source displacement h can be
taken on the outer Gaussian. Its derivative is p^(-r0/2) times a
Gaussian Hermite polynomial. In the expectation of alpha^(1/2),
exponential tilting shifts X by (z_l-z_j)/(2sqrt(p)); hence the
additional Hermite moments are bounded by a fixed polynomial in 1/p.
They too are absorbed into a smaller negative exponential. We obtain

    ||h -> B(z_j+hL)/s_j^(2-m)-1||_(C^2([-h0,h0]))
       +||h -> J(z_j+hL)/s_j^2-1||_(C^2([-h0,h0]))
                                      <=C exp(-c4/p), (15)

At the actual source point, (15) and stationarity imply

    b_1(z_j)=s_j[1+(1+O(exp(-c4/p)))/k],
    s_j=b_1(z_j)/c+O(exp(-c5/p)).                    (16)

On this physical neighborhood the native value b_1 is constant.
The canonical scalar receiver equation has derivative in s at least
one. Implicit differentiation, (15), and (7) therefore show that
s(z_j+hL)-b_1(z_j)/c and its first two h derivatives are exponentially
small. Factors k, m and their fixed powers are polynomial in 1/p
and are absorbed as above. Inserting these facts in the exact test
(9) gives

    sup_(|h|<=h0)|d^2/dh^2 Psi(z_j+hL)|
                                       <=C exp(-c6/p). (17)

There is no native material increment on this neighborhood. Thus
the paired completion is bounded by C exp(-c6/p)h^2 for |h|<=h0.

## 5. Full stable and Gaussian integration

For an even bounded row, pair the two signs of every physical mark.
Equation (17) controls all |h|<=h0 by the integrable function
C exp(-c6/p)h^2|h|^(-1-sigma). On |h|>h0 use the global bound (11),
whose stable integral is finite. This proves (2), with no deleted
tail or unpaired divergent term.

For W of variance B/k, the local paired contribution is exponentially
small by (17). The complementary Gaussian probability is at most
C exp(-c2 k), and (11) bounds its actual receiving values. This proves
(4). All source and receiver values outside the plateau are retained.

At the common source the feature b_1 stays one along its entire
physical sheet, so its native energy is zero. At the rare source
it stays d for |h|<=R and varies by at most e thereafter. Therefore

    k E_native,comp<=C k w_0 e^2 int_(|h|>R)nu_sigma(dh)
                                   <=C delta^4 R^(-sigma),

which is (3). The corresponding primary estimate is
k E_native,primary<=C delta^2 R^(-sigma).

## 6. The complement's Fisher is also negligible

Let theta=w_0K_0/P be the base posterior weight and eta=w_0s_0^mK_0/A
the colored posterior weight for this positive complement. The score
is DlogR_obs=-(a.L)(eta-theta)/p, up to the immaterial sign convention.
With beta=(s_0/s_1)^m,

    eta-theta=(beta-1)theta(1-theta)/[1+(beta-1)theta].

Equation (7) gives |log beta|<=C delta^2/p; hence

    |eta-theta|^2<=C exp(C delta^2/p)theta(1-theta).

Also R_obs^p<=1 and

    int P theta(1-theta)
      <=int sqrt(w_0K_0 w_1K_1)
      =sqrt(w_0w_1)exp[-|a|^2/(8p)].                 (18)

Substitution in V_comp=c p(1-p)int P R_obs^p|DlogR_obs|^2,
followed by the same exponential absorption, proves (5).

## 7. What this supplies and what remains outside scope

The primary slot in (1) is exactly delta times MRS37's one-slot
rare-sheet feature, so its optimized value, full completion, energy,
and Fisher scale by delta^2. The present note proves that filling its
uncolored common mass by a near-parallel positive feature does not
create the large complementary incoming credit of the orthogonal
two-color calibration RGCQ37. The complement's variation is only
O(delta^2), and its normalized likelihood-ratio perturbation cannot
overcome the fixed geometric Gaussian separation near either source.

An assembled countertest must still state the exponents, compare all
full stable terms, and distinguish static algebraic data from an actual
native optimizer history. This lemma does not make that temporal
realizability claim and does not refute the original regularity target.
