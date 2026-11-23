# SVM35 — Same-source velocity mollification and its exact weak material trace

20 November 2026. Author: `/root/duality_alternative`.
**Written auxiliary estimate; independent review requested.** The target
theorem remains open. This gives a concrete regularization of the ONE bounded
feature in CMF34 without averaging the original source row, replacing its
physical law, or assuming an adjoint density. The surviving limitation is
the strength of the material trace, stated explicitly below.

## 1. Original source and full receiving convention

Fix 0<sigma<2 and nu(dw)=|w|^(-d-sigma)dw. At an original source z=(x,v),
let lambda<=k(z,w)<=Lambda and k(z,w)=k(z,-w). Put

    L_k u(z)=(1/2) integral delta_w^2 u(z) k(z,w)nu(dw),
    Gamma_k(u)(z)=integral |u(x,v+w)-u(x,v)|^2 k(z,w)nu(dw).

Let 0<=g<=1 be a bounded classical stage field, with its original complete
velocity receiving fiber supplied. Choose a fixed nonnegative smooth even
probability rho supported in B_1, and let

    rho_e(v)=e^(-d)rho(v/e),       g_e=rho_e *_v g,   0<e<=1.

All estimates below freeze k at the ORIGINAL source where the displayed
operator is evaluated. They do not commute a varying source coefficient
through convolution. No spatial or temporal mollification is made.
For the time-dependent calculus below, the fixed source stop has a velocity
margin containing these mollifier shifts inside the original classical
region. One can reduce the permitted upper bound on e to that fixed margin.

## 2. Pointwise estimates using only original source square work

There are constants depending only on d,sigma,lambda,Lambda and rho such
that, at every classical source,

    |g_e-g|^2 <= C e^sigma Gamma_k(g),                         (S1)

    |D_v^m g_e|^2 <= C_m e^(sigma-2m) Gamma_k(g),  m>=1,       (S2)

    Gamma_k(g_e) <= C Gamma_k(g),                             (S3)

    |L_k g_e| <= C e^(-sigma/2) Gamma_k(g)^(1/2).             (S4)

These bounds include the full mark range. In particular, S4 does not require
an unweighted absolute paired-curvature bound for the unsmoothed g.

### 2.1 Value and derivative bounds

Write G(y)=g(x,v+y)-g(x,v), and E0=integral |G(y)|^2 nu(dy).
The comparison E0<=lambda^(-1)Gamma_k(g) is at this same source. On B_e,
rho_e(y)<=C e^sigma |y|^(-d-sigma), so Jensen gives S1. For m>=1 the
derivative kernel has zero integral, whence

    D_v^m g_e(x,v)=integral D^m rho_e(-y)G(y)dy.

Weighted Cauchy--Schwarz gives S2 because

    integral |D^m rho_e(y)|^2 |y|^(d+sigma)dy
                                    =C_m e^(sigma-2m).

### 2.2 The full square work remains on the same original source

For |w|>2e, Jensen and a two-term square bound give

    |g_e(v+w)-g_e(v)|^2
      <=2 integral rho_e(y)|G(w-y)|^2dy
         +2 integral rho_e(y)|G(-y)|^2dy.

In the first term |w-y| is comparable to |w|. Translation of w therefore
bounds its integral against nu by C E0. In the second term S1's proof gives
C e^sigma E0, while nu{|w|>2e}=C e^(-sigma). Its integrated cost is also
C E0.

For |w|<=2e and 0<=theta<=1, the derivative at v+theta w can still be
centered at the ORIGINAL v:

    grad g_e(v+theta w)
      =integral grad rho_e(theta w-y)G(y)dy.

Its kernel is supported in B_(3e), and the same weighted square estimate
is at most C e^(sigma-2) E0, uniformly in theta,w. The fundamental theorem
of calculus gives |delta_w g_e|^2<=C |w|^2 e^(sigma-2)E0. Integration on
|w|<=2e costs C E0. Finally k<=Lambda proves S3. This argument does not
insert square work at shifted source states.

### 2.3 Frozen-row convolution proves the operator estimate

For the ONE fixed source define the translation-invariant convolution
operator L_(k(z,.)) with that increment row, and set

    J_(e,z)(y)=L_(k(z,.)) rho_e(y).

Evenness and absolute L1 integrability of the paired rho increment give
integral J_(e,z)=0. Consequently

    L_k g_e(z)=integral J_(e,z)(-y)G(y)dy.                    (S5)

This freezes the source multiplier only inside an identity evaluating the
operator at that source. It makes no assertion about k at any other source.
Taylor expansion for |w|<=e and the bounded tail give

    |J_(e,z)(y)|<=C Lambda e^(-d-sigma),   |y|<=2e.

For |y|>2e, rho_e(y)=0, and its two receiving supports lie in e-balls about
the marks y and -y. Their stable densities are comparable to |y|^(-d-sigma),
so

    |J_(e,z)(y)|<=C Lambda |y|^(-d-sigma),   |y|>2e.

It follows by radial integration that

    integral |J_(e,z)(y)|^2 |y|^(d+sigma)dy<=C e^(-sigma).

Weighted Cauchy--Schwarz in S5 proves S4. Small and large physical marks
were both retained before this estimate.

## 3. Integration on the same original law

Let Z_t=(X_t,V_t) be an existing original even-row kinetic law with X'=V,
and stop at its true compact exit or horizon tau<=T. All exit jump receivers
use the original full g. Suppose

    E int_0^tau Gamma_k(g)(t,Z_t)dt <= E_g,
    E int_0^tau |b_g(t,Z_t)|dt <= B_g,
    b_g=(partial_t+v.grad_x+L_k)g.                           (S6)

Write M=E tau<=T. Direct integration of S1--S4 gives

    E int_0^tau |g_e-g|^2dt <= C e^sigma E_g,
    E int_0^tau Gamma_k(g_e)dt <= C E_g,
    E int_0^tau |L_k g_e|dt <= C e^(-sigma/2)sqrt(M E_g).    (S7)

Velocity derivatives have the corresponding integrated square bound from
S2. These are estimates on the actual original occupation. They are not
Lebesgue estimates or claims about its density.

## 4. Exact weak material trace and the small-corrector term

Let phi(t,x,v) be smooth, compactly supported in an interior time interval
and strictly inside the declared stopping region. Thus phi vanishes at the
initial/final time faces and at every actual exit endpoint, including an
overshoot. Write Y=partial_t+v.grad_x and A=Y+L_k. A fixed smooth norm N_phi
can be chosen to bound ||phi||_infinity, ||A phi||_infinity and
sup Gamma_k(phi)^(1/2), uniformly over the original bounded rows. For example
the source-compact suprema of Yphi, D_v^2 phi and phi suffice, with an
additional D_v phi bound for the square term.

Set e_g=g_e-g. The stopped product formula gives EXACTLY

    E int_0^tau phi Yg_e dt
      =E int_0^tau phi(b_g-L_k g_e)dt
        -E int_0^tau e_g Aphi dt
        -E int_0^tau Gamma_k(e_g,phi)dt.                    (S8)

Indeed A g_e=b_g+A e_g, and the expectation of the stopped product
phi e_g has zero endpoint terms. Its product drift is
phi A e_g+e_g Aphi+Gamma_k(e_g,phi). This proves S8 without assigning a
separate small absolute material derivative to e_g.

Since Gamma(e_g)<=2Gamma(g_e)+2Gamma(g), S3 and Cauchy--Schwarz yield

    |E int_0^tau phi Yg_e dt|
      <=N_phi B_g
         +C N_phi sqrt(M E_g)[e^(-sigma/2)+1+e^(sigma/2)].   (S9)

All source shifts, exits and full receiving increments in this calculation
are those of the same original law. There is no stopped-zero convention
for g, and no material derivative of a receiver-averaged law is inserted.

For CMF34, E_g+B_g<=C_R alpha+o_stage on its fixed original source stop.
Taking the stage limit first, and then e=alpha^gamma with 0<gamma<1/sigma,
makes S9 vanish for every fixed phi. For example gamma=1/(2sigma) gives
an O(alpha^(1/4)) weak material trace. The choices can also retain small
velocity derivative norms by taking gamma below the additional threshold
1/(2m-sigma) for a desired derivative order m.
When averaging prefixes with different birth times S, use the same fixed
INTERIOR AGE cutoff phi(t-S,z) on each cohort, with S kept in its immutable
record. Its derivative norms are uniform and its actual birth face is zero.
Alternatively retain the two product endpoint terms in S8 explicitly. A
single calendar cutoff is not automatically zero at every cohort's birth.

## 5. What this regularization does not establish

S7 gives a genuinely source-paid collision operator for a single ordinary
velocity mollification, plus small value error and retained jump square
work. S8 identifies the exact remaining material corrector. S9 is a bound
against FIXED smooth tests, with their explicit norm; it is not

    E int |Yg_e|dt ->0.

Taking phi to approximate sign(Yg_e), a source-dependent median witness,
or a rapidly varying spatial decoder would require paying N_phi. The
existing divergence of raw spatial-average material variation in NVA29 is
therefore not contradicted. In particular the conditional-fiber transport
coercivity in FVC cannot be invoked from S9 by dropping the test norm.

The next possible use is a source-relative compactness/duality argument
that consumes this weak material trace at a quantitatively controlled test
scale. No full-phase regularization or original-cohort overlap is concluded.

## Exact repository provenance checked

* CMF34, `research/2026-11-20-duality-regularisation/notes/duality_common_bounded_majority_feature_on_original_prefix.md`,
  68cdcecfb61b7f7b55162119993a01a4d071a6c3: one common bounded field, same
  original source energy/drift, and the residual coefficient row.
* SCT34, `research/2026-11-20-duality-regularisation/notes/mollification_source_paid_carre_current_transfer.md`,
  1d7ef4aedf913034ef121127d760a5788049864f: its constant-reference image of
  the signed current is a different regularization estimate; the current
  note does not claim to remove that note's coloured-row residual.
* NVA29, `research/2026-11-18-morning-continuation/notes/reviewer_native_raw_velocity_average_variation_and_receiving_work.md`,
  87ff2a7f737055a22553488382ec5edd71332432: raw spatial-average material
  variation and the unpaid original receiving-source work.
* DGW, `research/2026-11-14-continuation/notes/dynamic_average_generator_and_weak_velocity_work.md`,
  0e483b4b2d69e95a7c42f7e25258e30154634779: its rolling original future
  has paid extended-generator action but no claimed velocity smoothness.
* FVC, `research/2026-11-14-continuation/notes/conditional_velocity_fiber_dispersion_and_exact_transport_coercivity.md`,
  51672f7ed7c6f88610ddb4c0b660290f45356397: absolute material trace is the
  missing premise when converting exact fiber spread to spatial work.

The proof above is direct; no external regularization theorem is invoked.
