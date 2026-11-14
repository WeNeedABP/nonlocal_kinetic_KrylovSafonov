# Reference first-moment receiving fidelity and the exact spatial flux

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **RFM**, version 1.
Status: proved receiving estimate and exact current reduction; audit requested.

The complete reference measure, with one power of the relative velocity,
is dominated by a FINITE original-even receiving channel. This gives a
linear native transfer for velocity-regularized fields, including the
velocity derivative term in reference integration by parts. Removing the
unnecessary output weight is legitimate. The resulting first spatial
posterior flux remains signed and unpaid; its raw-bit identity is an
equivalent form of the original terminal reaction.

## 1. The original observation with constant output weight

Keep IRA's actual original first-product population M_t, immutable I,
and every original physical and reference mark. Use

    t=T-tau,  a=A tau,  z=log(tau_*/tau)>1,
    g(v)=<v>^(-d-sigma),  k(w)=exp(-<w>^beta), 0<beta<1,
    K_a(y)=int_a^infinity p_b(y)db/b,
    W=V+y,  F=X+tau W+epsilon Z.

In this note the OUTPUT weight is h(F)=1. Define

    dN=z^(-1)g(V)K_a(y)k(W)dM_t dy dP_Z,              (RFM1)
    p_i(f)df=N(F in df,I=i),  p=p_0+p_1,
    u(f)=p_1(f)/p(f),  R=int p u(1-u)df.

The density p already contains the factor 1/z. The Gaussian width is
fixed along each characteristic. A positive epsilon is sufficient for
all current statements below; the reference kernel also supplies the
displayed spatial score bounds at zero epsilon on a positive tau floor.

This change of output weight preserves IRA's finite mass, source floor,
and constant native fine budget. Indeed IRA5 with k and |w|^r k gives
the same bounds N(1)<=C int g dM and
E_N|F-X|^r<=C(tau^r+epsilon^r). The literal source floor only used a
positive lower bound for h on its retained compact set; h=1 improves
that bound. The sharp-decoder ordinary fidelity is bounded by the same
sender g measure, and its displacement/layer-cake argument is unchanged.
No fine budget for a different physical population is being introduced.

For fixed-positive-floor legality, PRC-L v2 first proves its Gaussian
posterior score, observation-shift, and L1 density chain-rule statements
for the output law BEFORE multiplication by h. Thus h=1 is allowed.
For this IRA variant the remaining reference integrals are bounded by
IRA5, while the full physical paired-small and large-receiver terms
are bounded as in RBE/PME. The original G has the simpler relative
derivatives of g(V)k(V+y); no spatial or coefficient derivative is added.

One can also retain PME's compact/tail error payment without h. Choose
0<r<min(1,sigma). PME's per-cohort moment estimate controls |X|^r,
and |F|^r<=C(|X|^r+tau^r|W|^r+epsilon^r|Z|^r). The full absolute
potential convolutions remain finite after inserting the rapidly
decaying factor <W>^r k(W), or its first derivatives in the reaction
term. Their |F|^r integral is therefore bounded at a fixed tau floor.
Markov's inequality gives an R^(-r) tail in place of PME's output-h
tail. The compact-output lower bound for p is unchanged with h=1.
This is still only a fixed-prefix conditional-error estimate.

## 2. A finite even channel pays the complete first moment

Let nu(dy)=|y|^(-d-sigma)dy and define the nonnegative even function

    b_1(y)=min(|y|^(sigma+1),1).

Uniformly in a>0 and v,y!=0, the following density inequality holds:

    g(v)K_a(y)|y|k(v+y)
              <=C g(v+y)b_1(y)|y|^(-d-sigma).          (RFM2)

For |y|<=1, use K_a(y)<=C|y|^(-d), the bounded unit translation
ratio of g, and k<=1. For |y|>1, put w=v+y. It suffices to bound

    [g(v)/g(w)] |y|^(sigma+1) k(w).

If |v|>=2|w|+2, this is at most C<v>^(1-d)k(w)/g(w), bounded
because d>=1 and k has the stated fast tail. In the complementary
region |y|<=C<w>, and the bound follows from
C<w>^(d+2sigma+1)k(w). This checks every large sender and receiver.

The associated natural receiving rate is uniformly finite:

    int [g(v+y)/g(v)] b_1(y)nu(dy)<=C.                 (RFM3)

Near zero the radial integral is int_0^1 dr; outside the unit ball
this is the full Student receiving-rate estimate. No reference-age
cutoff or large-velocity truncation has been introduced.

For 0<=f<=1 let

    D_g f(v,y)=g(v+y)/g(v)[f(v+y)-f(v)]
                 +g(v-y)/g(v)[f(v-y)-f(v)],
    A_g f(v)=int |D_g f(v,y)|nu(dy).

The harmless convention with an extra factor one half changes only C.
For i in {0,1}, put f_i=|f-i|, so f_i=f or 1-f. Even pairing and
RFM3 give

    int g(v+y)b_1(y)f_i(v+y)nu(dy)
      =g(v)f_i(v) int [g(v+y)/g(v)]b_1(y)nu(dy)
          +(g(v)/2)int b_1(y)D_g f_i(v,y)nu(dy)
      <=C g(v)[f_i(v)+A_g f(v)].                       (RFM4)

Combining RFM2 and RFM4 proves the useful pointwise receiving bound

    int g(v)K_a(y)|y|k(v+y)|f(v+y)-i|dy
               <=C g(v)[|f(v)-i|+A_g f(v)].           (RFM5)

It holds for any bounded measurable field with the displayed finite
curvature, with time and position frozen at their ACTUAL sender. In
particular it is not a transfer of an instantaneous curvature at W.
Multiplying by any output factor between zero and one also preserves
the inequality.

## 3. Application to the same velocity-regularized native field

Use the SAME VSR/VWT field

    f=F_l=P_l(gF)/g_l,  g_l=P_lg,  0<l<infinity fixed.

VWT's ground comparison also pays its full absolute centered curvature
under the ORIGINAL ground:

    A_g f<=C_l[A_(g_l)f+k_sigma(l)min(f,1-f)].          (RFM6)

To check RFM6, expand each of the two centered increments using
g/g_l. The main term is D_(g_l)f; the error is bounded by the two
first-increment integrals with multiplier min(|y|,1). VWT3 bounds
exactly those full integrals. No cancellation between absolute
centered differences is assumed.

Consequently the inherited same-law budgets imply

    int G_l(t)dt<=C_l d_j,
    G_l(t)=int g(V)[|f(t,X,V)-I|+A_g f(t,X,V)]dM_t.    (RFM7)

Let f_W=f(t,X,W). RFM5 gives the complete first-moment fidelity

    E_N[|Y||f_W-I|]<=C G_l(t)/z,  Y=W-V.              (RFM8)

VSR's pointwise derivative estimate
|grad_v f|<=C_l min(f,1-f) then also gives, for EVERY measurable
test r with |r|<=1,

    |E_N[Y.grad_v f_W r]|<=C_l G_l(t)/z.              (RFM9)

This includes a posterior-dependent test. It uses neither a spatial
derivative of f nor a source receiving curvature. At a fixed prefix
tau_f<=tau<=H and every critical weight 0<=omega<=Cz, horizon
averaging therefore yields

    int_T int_(tau_f)^H (omega/tau)
                  |E_N[Y.grad_v f_W r]|d tau dT
              <=C_l d_j log(H/tau_f).                 (RFM10)

The same estimate applies to replacement of I by f_W inside D_k,
because grad log k is bounded and the two squared losses differ by
at most 2|I-f_W|. This is a LINEAR native error at a fixed velocity
scale and fixed fine prefix. A uniform error on arbitrary growing
fine ranges is not asserted.

## 4. Exact reference integration by parts and normalization

Fix a smooth bounded predictor b(f), and set r=f_W-b(F). Define

    D_k[f_W,b]=E_N[Y.grad log k(W)r^2],
    L_a[f_W,b]=E_(M_t,Z)int p_a(y)g(V)k(W)r^2dy.

The second quantity is UNNORMALIZED: it contains no factor 1/z.
The identity div_y(yK_a)=sigma p_a and integration by parts in W
give exactly

    D_k[f_W,b]
       =-sigma L_a[f_W,b]/z
          -2 E_N[Y.grad_v f_W r]
          +2tau E_N[Y.grad_f b(F) r].                 (RFM11)

All integrations keep X,V and the Gaussian latent fixed. In this
derivative W changes and F changes by tau dW. Thus the first field
derivative is grad_v f_W, not T_W f or a spatial derivative of f.
The fast factor k removes the outer boundary. At a fixed positive
age floor, the inner kernel has no singular boundary. RFM2--3 and
the IRA first-moment convolution give integrable domination of the
derivative and cutoff terms.

For the actual IRA posterior u, or the posterior of any bounded target
depending on the latent variables but not on Z, Gaussian conditional
score estimates justify the last integral. Alternatively, the exact
reference likelihood at zero Gaussian floor has relative spatial
score at most C[tau^(-1)a^(-1/sigma)+tau^(-1)], and positive Gaussian
mixing preserves it. In particular the binary u has a pointwise
uniform gradient bound at each fixed positive tau floor. No time
derivative of a posterior is used.

If b=E_N[f_W|F], the last term is

    2tau int p(f) Cov_N(f_W,Y|F=f).grad b(f)df.         (RFM12)

If b is the original I posterior u, keep instead the exact conditional
moment E_N[Y(f_W-u)|F]. Replacing it by Cov_N(I,Y|F) is paid at a
fixed prefix by RFM8 and the just stated fixed-floor score bound.
It is not an identity before that replacement.

Crucially, the immutable bit itself has no W derivative. Applying the
same integration by parts directly to I-u(F) gives the EXACT raw-bit
identity

    D_k=-sigma L_a/z
          +2tau int p(f) Cov_N(I,Y|F=f).grad u(f)df.    (RFM13)

There is NO extra 1/z in front of the flux integral, since p already
contains that normalization. The lower-face term in RFM13 does have
1/z because L_a is unnormalized.

## 5. What the exact flux form does and does not accomplish

Substituting RFM13 into IRA's original identity gives

    partial_tau R
       =J-S+R/(tau z)-L_a/(tau z)
                -2 int p Cov_N(I,Y|F).grad u df.       (RFM14)

Thus the sigma dilation part of the sigma+1 lower face cancels
EXACTLY; one moving-lower-age face remains. If RKP is used to pay
the complete J, A may be chosen structurally large enough that its
C_1/A lower-face cost is below one half. A corresponding retained-core
version keeps RKR's negative physical forms. The first spatial flux
in RFM14 still has no proved favorable sign or critical risk bound.

RFM11 and RFM8--10 place that flux in the SAME velocity-regularized
field, with an explicitly paid velocity derivative and unchanged
posterior at each fixed prefix. They do not supply T_W f at an
instantaneous receiver. Differentiating f_W along an actual parent
still produces

    (partial_t+V.grad_x)f(t,X,W)
       =T_W f(t,X,W)+(V-W).grad_x f(t,X,W).

RTC's signed parent/receiver transport distinction remains. The raw
identity RFM13 is just the reverse of IRA's original reference
integration by parts, so no new gain may be claimed from it alone.
The positive new estimate is the finite-channel first-moment transfer
RFM5 and its linear same-field consequences. The target is unresolved.

Exact source bindings: IRA 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5;
RKP d2e192bdf1acc218c770f314434f07260a7b53a8;
VWT d3409471c116cdc61cd6f310fcf0deee84278c2b;
PME 1f641d29c99f84b4187d8cc7f23164539dfb0820;
PRC-L v2 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049, read in full.
RFS's first-moment kernel idea and /root's suggestion to set h=1
prompted the finite even-channel proof here. The exact raw-bit
equivalence was checked before making any current claim.
