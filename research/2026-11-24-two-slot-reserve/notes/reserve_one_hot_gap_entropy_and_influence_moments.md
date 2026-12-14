# One-hot Moreau gap controls output entropy and source-influence moments

Date: 24 November 2026 UTC. Author: /root/two_slot_reserve.
Identifier: **GEM38**.
Status: proved variational/entropy identities and bounds; independent audit
requested. The complete stable rough-row current remains open. No Bihari
closure, death-price estimate, or target theorem is inferred.

## 1. Actual one-hot functional and normalizations

Use WCM38, blob `907571e07a7901c9c772233e6f7481659d82c686`, on two
finite tagged source measures nu_0,nu_1. Their phase marginals may overlap;
the target is one-hot on the immutable tag. The observation ignores that
tag. Let nu=nu_0+nu_1, M=nu(1), P=K_Gamma*nu, 0<p<=1/4,
m=2/p, k>=1, t_0=k/(k+1), c=1/t_0. All source and output decisions
below are the ACTUAL ones for this same variational problem.

Write s_i for the active source decision on tag i; the off-target
source decision is zero. The maximum principle in CDF38 gives
0<=s_i<=t_0. Put b_i=s_i/t_0, and regard b as the corresponding
function on the tagged source space. Define

    R_i=K*(b_i^m nu_i)/P, g_i=R_i^p,
    I=sum_i int P g_i,
    H=(R_0+R_1)^p, O=g_0+g_1-H,
    Z=Q_car-M, T_2=int(1-b)^2dnu.                    (G1)

The original outputs are R_(o,i)=t_0^m R_i. Empty tags are omitted;
the formulas extend with 0 log 0=0 and zero Fisher. The zero-gap
case is understood by continuity. WCM gives 0<=Z<=M.

The root supplied the exact Euler identities

    Q_car=(k+1)int(1-s)dnu,
    int(1-b)dnu=Z/k,
    I=M+(1-1/k)Z-kT_2.                              (G2)

For completeness, stationarity says N_total=k int s(1-s)dnu.
Adding the fidelity term gives the first identity. Substituting
s=t_0 b then gives the other two. No approximate source value is
used in G2.

## 2. Separate actual amplitude loss from binary output overlap

Conditional Jensen on the full tagged posterior gives

    H>=K*(b^2nu)/P.

Consequently

    int P(1-H)<=int(1-b^2)dnu<=2Z/k.                (G3)

Concavity of the power gives O>=0, and H<=1, g_i<=1 give O<=1.
Using G2 and the same Jensen lower bound,

    int P O <=I-int b^2dnu
       =(1+1/k)Z-(k+1)T_2 <=2Z.                   (G4)

These two quantities are different. The first measures actual
source-amplitude attenuation. The second is the binary power
overlap after factoring out that attenuation. Neither is replaced
by an independent posterior pair or a phase-label approximation.

We need one elementary uniform binary inequality. For 0<=r<=1/2,
let a=(1-r)^p, d=r^p and o=a+d-1. Then

    o>=d-r>=c_0 d,
    c_0=1-2^(-3/4)>1/3,
    a(-log a)<=1-a<=r<=d.

Since o<=d, these imply

    a(-log a)+d(-log d)<=3 o log(e/o).              (G5)

At r=0 use the continuous value zero. The bound is uniform over
0<p<=1/4. Apply it to r=min(R_0,R_1)/(R_0+R_1).
Factoring g_i=H [R_i/(R_0+R_1)]^p gives pointwise

    sum_i g_i(-log g_i)
       <=2(1-H)+3 O log(e/O).                      (G6)

Indeed the amplitude term is H sum_i a_i(-log H), bounded by
2H(-log H)<=2(1-H); the remaining term is H times G5 and
log(eH/O)<=log(e/O).

Let E=sum_i int P g_i(-log g_i). The function x log(e/x) is
concave on [0,1]. Jensen, G3--4, and 0<=Z<=M therefore give

    E<=4Z/k+6 Z log(eM/Z)
      <=10 Z log(eM/Z).                             (G7)

To check the factor 6 when 2Z>M, use int P O<=M and
M<=2Z<=2Z log(eM/Z). If 2Z<=M, monotonicity of
x log(eM/x) gives the same bound from int P O<=2Z.
This proves an actual entropy-to-gap estimate, including arbitrarily
small output ratios. It is not a derivative conclusion from a small
functional value.

## 3. The exact source/output entropy and the Gaussian Fisher bound

For each slot put B_i=K*(R_i^(p-1))>=1 and form the two analytic
joint measures of CDF38:

    dN_i=nu_i(dz)K(y-z)b_i(z)^m R_i(y)^(p-1)dy,
    dPi_i=nu_i(dz)b_i(z)^m B_i(z)K(y-z)dy.

Both have mass I_i=int P g_i. The equal-mass relative entropy is

    D_i=[(1-p)/p]int P g_i(-log g_i)
                              -int b_i^m B_i log B_i dnu_i.

In particular, with

    S=sum_i int b_i^m B_i log B_i dnu_i>=0,

the EXACT total source/output entropy is

    D_sum=[(1-p)/p] E-S>=0.                         (G8)

CDF38's sourcewise Jensen argument proves finiteness before the
subtraction, and its Gaussian-noise comparison needs no physical
source moments. The negative term S is retained here explicitly.

Let xi=Gamma^(-1/2)(y-z), and let a_i(y) and a_base(y) be its
conditional means under the tilted slot and the ordinary base
posterior. The exact score identity is
Gamma^(1/2)grad log R_i=a_base-a_i. CDF's entropy moment bound,
together with g_0+g_1<=2 and I<=2M, gives

    sum_i int P g_i|Gamma^(1/2)grad log R_i|^2
       <=8D_sum+4n(log2)I+4nM
       <=8D_sum+10nM.                              (G9)

For the actual one-hot Fisher, in the convention of CDF,

    V_car=c p(1-p)sum_i int P R_(o,i)^p
                                      |L^T grad log R_(o,i)|^2,
    kappa^2=||Gamma^(-1/2)L||_op^2,

G8--9 therefore prove the retained-source version

    V_car<=t_0 kappa^2{
        8(1-p)^2 E-8p(1-p)S
        +p(1-p)[4n(log2)I+4nM]}.                  (G10)

In particular G7 yields

    V_car<=kappa^2[80 Z log(eM/Z)+10npM].           (G11)

For Gamma=p Sigma, multiply G11 by p to obtain the corresponding
natural-scale copy bound. The additive pM term is not declared
gap-relative or silently discarded. A closing argument would still
have to account for it and for the other literal current terms.

## 4. A positive joint loss gives a stronger source-influence moment

There is a related estimate with NO additive pM remainder, for a
different object. Let f_i(y)=R_(o,i)(y)^(p/2)=t_0 sqrt(g_i(y)).
At a source of tag i define the actual nonnegative joint loss

    ell_i(z,y)=c[(1-p)sum_j f_j(y)^2
               +p s_i(z)^m f_i(y)^(2-m)
               +k(1-s_i(z))^2]-1.                 (G12)

Weighted Young and completion of s^2+k(1-s)^2 give ell_i>=0.
Its source Gaussian mean is the canonical insertion gap
h_i=Phi_i-1, and

    sum_i int nu_i(dz)K(y-z)ell_i(z,y)dy=Z.         (G13)

Let a=k+2>=1 and T_i=p t_0 b_i^m R_i^(p-1). The actual bounds
0<=s_i<=t_0 and sum_j f_j^2<=2t_0^2 imply

    0<=ell_i<=a+T_i,
    log^+T_i<=[(1-p)/p](-log g_i).                 (G14)

For any 0<=x<=a+T with a>=1,

    x log x <=x log(2a)+2T log^+T.                 (G15)

If x<=2a this is immediate. Otherwise T>x/2, x/(2a)<=T,
and the remaining logarithm is at most 2T log T. Since

    sum_i int nu_i K T_i log^+T_i
                                   <=t_0(1-p)E,

G13--15 show

    sum_i int nu_i K ell_i log ell_i
                   <=Z log[2(k+2)]+2t_0(1-p)E.     (G16)

Compare the loss-weighted joint measure ell_i nu_i K, of mass Z,
with (Z/M)nu_i K, which has the same mass and original standard
Gaussian noise. The entropy moment argument used in CDF now gives

    W_2:=sum_i int nu_i K ell_i |xi|^2
       <=4Z log[2(k+2)M/Z]+8t_0(1-p)E
                                      +2nZ log2.   (G17)

In particular W_2<=C_n Z log[e(k+2)M/Z] by G7. This controls
the full unbounded-output tail of the positive loss; it does not
follow from merely bounding the native insertion influence.

For 0<sigma<2, Holder on the SAME loss measure also gives

    W_sigma:=sum_i int nu_i K ell_i |xi|^sigma
       <=Z^(1-sigma/2) W_2^(sigma/2)
       <=C_(n,sigma) Z
                     {log[e(k+2)M/Z]}^(sigma/2).   (G18)

This is a literal Gaussian-noise moment of the joint loss. No
stable physical-current comparison is included in G18.

## 5. Consequence for the canonical insertion gradient

At every inserted source phase the source decision is canonical.
Differentiating its Gaussian mean uses the source Euler equation,
so source-response first derivatives cancel exactly:

    Gamma^(1/2)grad h_i(z)=int K(y-z)xi ell_i(z,y)dy.

Cauchy--Schwarz with the NONNEGATIVE loss therefore proves

    sum_i int |Gamma^(1/2)grad h_i|^2/h_i dnu_i
                                                    <=W_2.   (G19)

At h_i=0 the quotient is taken to be zero; the same integral
formula gives zero gradient. Smoothness and the calculation may
first be made on a fixed positive covariance band. G17 justifies
the integrated moments without assumptions on source second moments.

G19 is a relative gradient-energy estimate for the actual source
influence. It is NOT the output Fisher in G10, and it is NOT yet
a full-mark bound for int q delta_h^2 Phi: finite shifts evaluate
canonical receivers away from the old source measure. No estimate
on those shifted measures is supplied by G19 alone.

## 6. Remaining use and obstruction to overinterpretation

The proved outputs are the gap entropy G7, the exact source-entropy
retention G8/G10, the Fisher upper bound G11, and the positive-loss
Gaussian moment and influence-gradient bounds G17--19. They apply
to the actual one-hot source decisions and continuous tagged priors.

A prospective stable-current comparison could use G18's fractional
logarithmic moment, but it must still relate it to the true receiving
source minimization and the original q-weighted current. An infimum
of Gaussian convolutions is not automatically a supersolution.
Similarly, passing from the old-source gradient in G19 to finite
stable receivers would require an additional argument. No source
localization or unspent receiving credit has been asserted here.

The original source constraints, any actual stopped-law death measure,
and the observer copy remain separate obligations when these analytic
bounds are inserted into a complete research proof.
