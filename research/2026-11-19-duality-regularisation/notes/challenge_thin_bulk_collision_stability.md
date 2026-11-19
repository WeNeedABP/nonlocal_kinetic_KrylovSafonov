# Sharp-power collision coercivity survives a small arbitrary contaminating mass

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: reconstructed auxiliary theorem; independent audit requested.
This extends the independently audited thin-fiber collision theorem to
a prior having a sufficiently large thin component and an arbitrary
remaining component. The allowed contamination is structural after the
power is fixed, but can be exponentially small in its distance from one.
No moving decomposition or physical-time regularity conclusion is claimed.

## 1. Statement and fixed notation

Use the notation of `duality_sharp_power_thin_fiber_collision.md`, frozen
blob `975b63d48e220dc9163178c2f5d84d32bed85aa6`, audited independently in
`../audits/challenge_audit_sharp_power_thin_fiber.md`, blob
`23cb4e2d72f2d9073d02851a5f2123ab47366990`.

Thus `d>=1`, `0<sigma<2`, `b=1-sigma/2`, `m>0`, `p>=1`,

    Q_p(h)=[[2h^(p+2)I,-h^(p+1)I],[-h^(p+1)I,h^p I]],
    epsilon=h^(p/2)/sqrt(2),              m epsilon^2<=1,
    J=Psi_m *_v,                         S=G_(Q_p(h))*,
    ell_h(X,V)=V+X/(2h).

Fix L<infinity and split one finite nonnegative original prior as

    mu=mu_G+mu_B,      M=M_G+M_B>0,      delta=M_B/M,
    supp(mu_G) subset {|ell_h(X,V)-u0|<=L epsilon}.          (R1)

The bad component mu_B is arbitrary. No moment, density, support, or
regularity condition is imposed on it. Write

    f_i=S mu_i,        g_i=J f_i,        i=G,B,
    f=f_G+f_B,         g=g_G+g_B,        r=f/g,
    a=q-1 in (0,1],
    M_epsilon=integral_(|w|<=epsilon)Psi_m(w)dw,
    W=M_epsilon^a,
    F(mu)=W integral f^(1+a)g^(-a).

Its original-measure derivative is

    U=W[(1+a)alpha-a beta],
    alpha=S(r^a),          beta=S J(r^(1+a)).               (R2)

Every original source row remains increment even with
`lambda<=k(z,w)<=Lambda`, and its full generator is L_k.

There exist fixed K>=1 and positive constants C,c, depending only on
`d,b,sigma,L,lambda,Lambda`, such that the following holds. For all
sufficiently small a>0, if

    delta<=1/4,
    (M_B/M_G)^a<=lambda/(8 Lambda D_K),                     (R3)

where D_K<infinity is a fixed constant specified in the proof, then

    integral mu(dz) L_k U(z)
       <=epsilon^(-sigma)
          [C Lambda(aM+M_B)
                       -c lambda K^(-sigma)a^(sigma/2)M_G]. (R4)

In particular, choosing a first and then delta sufficiently small gives

    integral mu(dz)L_k U(z)
       <=-c' lambda K^(-sigma)a^(sigma/2)M epsilon^(-sigma). (R5)

All choices are independent of h, the spatial concentration of either
component, and the oscillation or history dependence of the actual rows.
At `p=2/sigma`, (R5) has negative scale M/h. One permissible smallness
condition for delta has the form

    delta<=min{1/4, (1/2)[lambda/(8 Lambda D_K)]^(1/a),
                     c_1(lambda/Lambda)K^(-sigma)a^(sigma/2)}. (R6)

The constants in (R6) may be reduced once to absorb the positive a term
by choosing a sufficiently small, since sigma/2<1.

## 2. A sharp global ratio bound, including the arbitrary component

Let

    phi=G_(epsilon^2),       k_epsilon=Psi_m*phi,
    k0=k_epsilon(0),         r0=phi(0)/k0,
    A0=r0^a.

For every variance q_G in the Gamma mixture,

    G_(epsilon^2+q_G)(y)
       >=[epsilon^2/(epsilon^2+q_G)]^(d/2) phi(y).

Integrating gives `k_epsilon>=phi/r0` pointwise. After conditioning on
the Gaussian x observation, the same inequality holds for any positive
mixture of velocity centers. Consequently, for the FULL arbitrary prior,

    0<r<=r0,       0<=alpha<=A0,
    F(mu)<=W A0 M.                                        (R7)

The inherited all-order kernel calculation gives

    c<=M_epsilon r0<=C,
    c<=W A0<=C,                0<a<=1.                    (R8)

Thus the normalized functional has a mass bound even after contamination.
No thin-support premise was used for (R7).

For the good component alone write `r_G=f_G/g_G`,
`alpha_G=S(r_G^a)`, and `beta_G=SJ(r_G^(1+a))`. The audited thin-fiber
estimates give, uniformly at all good sources and all output points,

    alpha_G(z)>=A0 exp(-C_L a),             z in good tube,
    0<=beta_G(z')<=C_L A0,                  every z'.      (R9)

In diagonal coordinates y=v+x/(2h), they also give

    exp[-(s+L)^2/2]<=r_G/r0<=1,
    r_G/r0<=C_L exp(-s^2/8),
    s=|y-u0|/epsilon.                                    (R10)

## 3. The denominator contamination costs only its mass at good senders

Set `t=g_B/g_G`. Since the numerator only increases,

    r>=r_G/(1+t),
    r^a>=r_G^a(1+t)^(-a).

The elementary bound `1-(1+t)^(-a)<=a t` therefore gives

    integral mu_G alpha
       =integral f_G r^a
       >=integral f_G r_G^a-a integral g_B r_G^(1+a)
       >=A0 exp(-C_L a)M_G-C_L a A0 M_B.                 (R11)

The last term is bounded by moving J and S onto the GOOD test beta_G
and using its GLOBAL estimate in (R9). This is the crucial uniformity:
the bad component can be spatially remote, highly concentrated, or
have unbounded velocity; its contribution still costs only M_B.

After reducing a0>0 structurally, `M_B<=M_G/3` implies

    integral mu_G alpha>=A0 M_G/2.                        (R12)

For every mark with `|w|>=epsilon`, (R7) implies pointwise

    (delta_w^2 alpha(z))_+<=2[A0-alpha(z)].

Integrating this against mu_G and using (R11) gives

    integral mu_G (delta_w^2 alpha)_+
       <=C_L a A0(M_G+M_B).                              (R13)

This pays all adverse large receiving marks, including those not used
for the negative annulus below.

## 4. Small good-source marks retain the factor a

For `|w|<=epsilon`, differentiate the outer Gaussian defining alpha
twice in the velocity direction and subtract the constant A0. By (R7),
the integrand's sign-normalized size is exactly

    1-(r/r0)^a
       <=1-(r_G/r0)^a+(r_G/r0)^a[1-(1+t)^(-a)]
       <=C_L a(1+s^2)+a t.                               (R14)

Choose a fixed variance enlargement `c_G=3/2`. The Gaussian derivative
bound gives, for every unit velocity direction e,

    |D_e^2 phi(y)|<=C_d epsilon^(-2)G_(c_G epsilon^2)(y). (R15)

After integrating source points of mu_G, the enlarged kernel at an
intermediate shift `theta w`, `|theta|<=1`, is a density f_tilde with
the same Gaussian x weights and y-center support enlarged from L to
L+1. Its mass is M_G. In the diagonal coordinates, the lower bound for
g_G and the enlarged Gaussian upper bound give

    f_tilde(x,y)/g_G(x,y)
       <=C_L r0 exp[-|y-u0|^2/(C_L' epsilon^2)],           (R16)

where C_L' can be chosen at least 2. To check the Gaussian decay, the
quadratic coefficient is `-1/(2c_G)+1/4=-1/12`; the bounded-center
linear terms are absorbed by completing a square.

Convolving (R16) by J in y gives the uniform bound

    ||J(f_tilde/g_G)||_infinity<=C_L.                     (R17)

Indeed the convolution of its Gaussian envelope is bounded by
`C r0 epsilon^d k_(C_L' epsilon^2/2)(0)`. The latter kernel maximum is
at most k_epsilon(0) after enlarging C_L' if needed, so
`r0 epsilon^d k0=phi(0)epsilon^d=(2pi)^(-d/2)` pays the expression.
The possibly complicated x-dependent prior weights cancel in (R16).

It follows that

    integral f_tilde t
       =integral g_B f_tilde/g_G
       =integral f_B J(f_tilde/g_G)<=C_L M_B.              (R18)

The polynomial term in (R14), integrated against f_tilde, is bounded
by C_L M_G. Equations (R14)--(R18), the centered Taylor formula, and
the original row upper bound therefore yield

    integral mu_G k(z,w)(delta_w^2 alpha(z))_+
       <=C_L Lambda a A0(M_G+M_B)|w|^2/epsilon^2,
                                             |w|<=epsilon. (R19)

There is no derivative of an x-conditional prior or of k in this proof.
Together with (R13), the positive part of the entire good-source paired
alpha collision is bounded by

    C_L Lambda a A0 M epsilon^(-sigma).                   (R20)

## 5. Arbitrary bad-source marks and the second test component

For alpha, (R7) and the L1 Gaussian derivative estimate give at every
source point, with no good-support premise,

    |delta_w^2 alpha|
       <=C_d A0 min(|w|^2/epsilon^2,1).

Hence the bad-source alpha contribution is at most

    C Lambda A0 M_B epsilon^(-sigma).                     (R21)

For beta, positivity and the Gaussian paired-shift identity imply

    delta_w^2 beta(z)
       >=-C min(|w|^2/epsilon^2,1)beta(z).

Therefore its adverse contribution, integrated over the WHOLE prior,
satisfies

    -a W integral mu L_k beta
       <=C Lambda a epsilon^(-sigma) W integral mu beta
       =C Lambda a epsilon^(-sigma) F(mu)
       <=C Lambda a W A0 M epsilon^(-sigma).              (R22)

The equality uses `integral mu SJr^(1+a)=integral g r^(1+a)`.
It avoids any logarithmic supremum bound for the bad component's beta.
The row may vary at each source; only its upper bound and evenness
were used in this one-sided estimate.

## 6. A negative annulus persists when delta^a is small

Let `R_a=K a^(-1/2)`, with fixed K>=2L+1 to be chosen, and consider

    R_a epsilon<=|w|<=2R_a epsilon.                        (R23)

Since `(x+y)^a<=x^a+y^a` for `0<a<=1`,

    r^a<=(r_G+f_B/g_G)^a<=r_G^a+(f_B/g_G)^a.              (R24)

The good term in a receiving alpha average satisfies the audited bound

    integral mu_G alpha_G(z+(0,w))
       <=A0 M_G C_L^a
                exp[-a(R_a-L)^2/(2(4+a))].               (R25)

Choose K depending only on L,d and lambda/Lambda so the right side is
at most `lambda A0 M_G/(8 Lambda)` for `0<a<=a0`.

For the contamination term, set `f_(G,w)(x,v)=f_G(x,v-w)`.
Gaussian and Bessel lower bounds with the same good center support give

    sup f_(G,w)/g_G
       <=C_L r0 exp[C_L(1+|w|^2/epsilon^2)].               (R26)

This follows from the same completion of the Gaussian square as (R16),
now allowing the center displacement w. Holder's inequality yields

    integral f_(G,w)(f_B/g_G)^a
       <=M_G^(1-a)
               [integral f_(G,w) f_B/g_G]^a
       <=A0 D_K M_G^(1-a)M_B^a,                           (R27)

where D_K is finite and independent of h and a in `(0,a0]`: in (R23),
`a|w|^2/epsilon^2<=4K^2`. All fixed constants in (R26), raised to a,
are uniformly bounded. This is the origin of the genuine delta^a cost.

Under (R3), equations (R24)--(R27) give

    integral mu_G alpha(z+(0,w))
       <=lambda A0 M_G/(4 Lambda),           w in (R23). (R28)

The sender bound (R12) then gives, with the ORIGINAL row,

    integral mu_G k(z,w)[alpha(z+(0,w))-alpha(z)]
       <=Lambda integral mu_G alpha(z+(0,w))
                    -lambda integral mu_G alpha(z)
       <=-lambda A0 M_G/4.                               (R29)

This is an integrated source-row estimate; no receiving coefficient is
inserted. On the symmetric annulus, increment evenness identifies its
one-sided form with the paired original generator. Integrating (R29)
over the complete annulus gives

    integral mu_G L_(k,annulus)alpha
       <=-c_(d,sigma)lambda A0 M_G K^(-sigma)
                           a^(sigma/2)epsilon^(-sigma).   (R30)

Every remaining mark is retained and its adverse part is bounded by
(R20); the full tail is not removed or relabeled as an arbitrary source.

## 7. Combination, critical reaction, and exact scope

Combine the negative annulus (R30), the positive good-source bound
(R20) on its complement, the bad-source bound (R21), and the entire
beta estimate (R22). Multiply the alpha terms by `(1+a)W` and use
(R8). This gives (R4). Since `M_G>=3M/4`, a sufficiently small fixed a
and then (R6) give (R5).

The sharp weight has `W'/W<=pd a/(2h)` by radial monotonicity of Psi_m.
Together with (R7)--(R8), this gives for the present contaminated prior

    0<=W' integral f^(1+a)g^(-a)<=C pd a M/h.               (R31)

At `p=2/sigma`, the negative `a^(sigma/2)M/h` collision scale can again
dominate this O(a) reaction by fixing a sufficiently small. Its actual
sign and the finite face must still be retained in the chosen
physical/auxiliary identity.

The result uses one declared good tube for one original prior at one
scale and physical time. It allows a uniformly small arbitrary bad mass,
and is uniform in how that bad mass is distributed. It does not create
such a decomposition for a general evolving law. In particular, applying
it after a time- or scale-dependent reclassification requires the exact
new current/source terms. Nor does (R5) prove that the conditional spatial
score is paid outside the near-thin regime. Those remain separate parts
of the proposed conditional-spread versus collision mechanism.
