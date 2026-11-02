# Quantitative temporal trace pairing for every weighted pressure clock

Date: 2026-11-02. Author: /root/rank_source, following /root's proposed
RTP--RCT--CCP fractional pairing.
Status: candidate auxiliary theorem; independent audit requested.
This improves temporal trace stability, including singular pressure.
It does not estimate the spatial/rank entropy derivative.

## TSP1. Buffered variables and two paid fractional norms

Fix nested compact time intervals strictly inside the buffered actual
horizon. All cutoffs below are smooth and supported in the larger
interval, and equal one on a neighborhood of the smaller one. Let A
be the nonnegative conditional weighted partner clock, or a retained
positive clock dominated by a constant times it. CCP gives, for some
eta>0,

 integral E|A_(t+delta)-A_t|^2 dt<=C delta^(1+eta).       (TSP1)

Its L2 terminal value is finite. Consequently, for

                     s<(1+eta)/2,

the localized primitive has finite L2(Omega;H^s(time)) norm. This
follows directly by integrating TSP1 against delta^(-1-2s)d delta;
the exponent at zero is eta-2s>-1. We will choose s>1/2.

Let f_h(t,omega) be RTP/RCT's regulated reverse version of the ordinary
source-tag mean a_h(t,Z_t). It equals that mean dt dP-almost everywhere.
RTP supplies its time-translation bound, and its local supremum is L2.
For every 0<r<1/2 and 0<h<=1,

 E||chi f_h||_(H^r(R))^2
       <=C_(r,chi,T) h^(-2r)(lambda/h+lambda^2).        (TSP2)

To verify the h dependence, integrate RTP7 for delta<h. Its coefficient
is C(1+T/h)(lambda/h+lambda^2), and
integral_0^h delta^(-2r)d delta=h^(1-2r)/(1-2r).
For delta>=h use the ordinary L2 bound and integrate delta^(-1-2r),
which contributes O(h^(-2r)). Smooth cutoff increments add only the
same ordinary L2 bound. No exponential in T/h occurs.

Choose

  0<r<1/2,  1/2<s<(1+eta)/2,  theta=r+s-1>0.           (TSP3)

For example r=1/2-eta/8 and s=1/2+3eta/8 give theta=eta/4
when the fixed exponent eta lies in (0,1).

## TSP2. A uniform dual norm for every bounded clock weight

For any bounded measurable real g(t,omega), define on the time
interval

                   B_g(t)=integral_(s_0,t] g(q)dA_q.

Then |B_g(t)-B_g(s)|<=||g||infinity(A_t-A_s). Its L2 norm and H^s
increment seminorm are bounded by the corresponding ones of A times
||g||infinity. Localize B_g with a smooth cutoff equal one where the
test is supported. The resulting compactly supported primitive has
the same bound, and its derivative therefore belongs to H^(s-1).
The cutoff-derivative term vanishes on the test support. It follows
that, for a compactly supported temporal test F,

 |integral F(t)g(t)dA_t|
   <=C ||g||infinity ||F||_(H^(1-s))
                           ||A||_(H^s on larger interval).       (TSP4)

This argument applies pathwise wherever the displayed norms are
finite. The weight g need not be adapted, smooth, a state function,
or independent of F. This is a norm bound on the signed measure g dA,
not a new stochastic identity.

For a regulated F with H^r regularity and r>1-s, its ordinary Stieltjes
integral agrees with this Sobolev pairing. Indeed time mollifications
converge in H^(1-s), while they converge pointwise at every continuity
point of F. A continuous A gives zero mass to the countable jump set,
and bounded pathwise suprema pay dominated convergence. Thus no new
choice of point values is made by the duality argument.

## TSP3. Strong L1(dA) stability under temporal mollification

Let f_(h,epsilon) be a smooth time convolution of chi f_h, with chi=1
on a neighborhood of the retained interval. The Fourier multiplier
bound for convolution gives

 ||f_(h,epsilon)-f_h||_(H^(1-s), retained)
                   <=C epsilon^theta ||chi f_h||_(H^r).          (TSP5)

One can verify it from
|1-hat rho(epsilon xi)|<=C min(1,epsilon|xi|)^theta;
the strict positive margin in TSP3 is exactly what is used.

In TSP4 choose g to be the sign of f_(h,epsilon)-f_h, including a
fixed nonnegative smooth time cutoff. The norm bound is uniform over
this possibly path-dependent sign. Hence it proves the STRONG bound

 E integral_retained |f_(h,epsilon)-f_h|dA
    <=C epsilon^theta
       [E||chi f_h||_(H^r)^2]^(1/2)
       [E||A||_(H^s, larger)^2]^(1/2)
    <=C epsilon^theta h^(-r)(lambda/h+lambda^2)^(1/2). (TSP6)

This improves qualitative RCT temporal tracing with a quantitative
rate, and it covers singular as well as regular pressure. It does
not require a bounded clock density with respect to dt. The same
bound is uniform after multiplication by ANY bounded receiving clock
weight, with its sup norm as an extra factor.

A nonnegative mollifier and nonnegative cutoff keep f_(h,epsilon)
nonnegative. Since log(1+x) is 1-Lipschitz on x>=0, TSP6 also gives
the same L1(dA) estimate for the values log(1+f_(h,epsilon)) and
log(1+f_h). This is an estimate of the LOG VALUE, not its spatial
derivative.

## TSP4. Quantitative root freezing on singular pressure too

The same Fourier estimate for time translations yields

 E integral_retained |f_h(t+q)-f_h(t)|dA_t
      <=C |q|^theta h^(-r)(lambda/h+lambda^2)^(1/2),    (TSP7)

when the translated interval stays in the larger buffer. Let
nu_omega(dt,dw) be a slope-marked retained root clock with time marginal
dA_t and delta_0<=|w|<=M_0. Its linearized Gaussian kernels are

            K_(epsilon,w)(q)=|w|g_(sqrt(2)epsilon)(wq).

They are bounded by one common scaled integrable Gaussian envelope.
Integrate TSP7 against that envelope. The result is

 E integral nu_omega(dt,dw) integral K_(epsilon,w)(q)
                        |f_h(t+q)-f_h(t)|dq
      <=C_(delta_0,M_0) epsilon^theta
                   h^(-r)(lambda/h+lambda^2)^(1/2)
                   +a paid buffered Gaussian tail.                (TSP8)

Thus the ROOT-FREEZING part of the latent Gaussian argument now has
a quantitative L1 estimate even for singular pressure. RTP8 gave a
stronger O(epsilon) squared-error estimate after an ordinary-time
density cap; TSP8 trades that rate for a scope with no such cap.

The actual root-to-tube nonlinear linearization still has the earlier
qualitative error. More importantly, the spatial observation posterior
is not the temporal convolution f_(h,epsilon). The shared-observation
posterior recovery step remains separate on singular pressure.

## TSP5. Why this does not yet close the receiving entropy current

The convolution here acts on the process t->a_h(t,Z_t) ALONG AN
ACTUAL TRAJECTORY. It need not be a deterministic function of the
single current phase state. The estimate gives a canonical stable
pairing with dA and any bounded clock weight, and a logarithmic value
trace. It does not control partial_r log(1+a_h(t,r)), convert that
distributional derivative into a bounded clock weight, or remove
the velocity denominator in the signed current.

Consequently it can be combined with a fixed-gap current only while
retaining its inverse-gap constant. It is not a permission to insert
the nonlinear receiving derivative into RID or GCD without the
remaining chain-rule/integrability argument.

Dependencies: RTP and RCT for the regulated ordinary tag-mean process;
CCP for TSP1; AES/WCP/PWM for the clock and moment scope. The Fourier
and fractional-norm estimates above are proved directly in one time
dimension and require no additional PDE regularity theorem.
