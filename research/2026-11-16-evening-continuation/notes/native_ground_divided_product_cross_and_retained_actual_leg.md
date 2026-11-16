# Exact ground division of the native product cross source

Date: 2026-11-16 UTC. Author: `/root/native_information`.
Identifier: **GDC26**, version 1.
Status: complete source-algebra and conditional reference consequence;
independent audit requested. Dimension one, 0<sigma<1.

This note addresses the division-by-g interface left explicit in GWT/PCF.
It does not replace the actual HVR backward leg by a reference leg. The
source algebra below identifies exactly which term PCF pays, which new
zeroth-order term it creates, and what remains after actual Duhamel.

## 1. Exact product cross form under the natural ground

Use PCF's actual natural parent, immutable bit I and common field
0<=U<=1. Write

    r(v)=c< v >^(-1-sigma),      g(v)=epsilon0 r(v),
    eta_g(v)=r(v)g(v)/a_*,      a_*=int r g,
    Q(v,w)=q(v,w)g(v+w)/g(v),  0<=q<=Lambda.

Parent gates alpha_s are bounded and independent of the fresh velocity.
All source integrals below mean ds E_parent alpha_s at X_s, with the
original birth history and bit retained. Define

    <C^g,phi>=int_source int eta_g(v)Q(v,w)
                                      Delta U Delta phi dv nu(dw).

Division of a distribution means <C^g/g,psi>=<C^g,psi/g>.
Substituting the EXACT receiver-row product gives

    <C^g/g,psi>
       =(1/a_*)int_source int r(v)q(v,w)Delta U
           {Delta psi-[g(v+w)/g(v)-1]psi(v)}dv nu(dw)
       =<C^r,psi>+<R,psi>,                               (GDC1)

where

    <C^r,psi>=(1/a_*)int_source int r(v)q(v,w)
                                      Delta U Delta psi dv nu(dw),

    R(ds,dx,dv)=E_parent alpha_s delta_(X_s)(dx)r(v)b_s(v)dv ds,
    b_s(v)=-(1/a_*)int q(v,w)Delta U
                                [g(v+w)/g(v)-1]nu(dw).    (GDC2)

No drift is silently discarded: C^g is the specified jump cross form,
not the entire natural generator. Any separate canonical drift term in
a different identity remains separate. Equation GDC1 is an exact
full-tail distributional identity on the declared class.

## 2. The new zeroth-order term is small in actual source mass

The following full first-difference Student estimate holds precisely
in the range used here:

    int |r(v+w)-r(v)|nu(dw)<=C r(v),       0<sigma<1.     (GDC3)

For |w|<=1, bounded logarithmic derivatives and bounded shifts give
|r(v+w)-r(v)|<=C r(v)|w|, whose Levy integral is finite when sigma<1.
For |w|>1, use PCF7's complete-tail convolution bound and the finite
large-mark mass. No receiving velocity cutoff is inserted.

Since g is a CONSTANT MULTIPLE of r,

    r(v)|g(v+w)/g(v)-1|=|r(v+w)-r(v)|.                 (GDC4)

It follows first that |b_s(v)|<=C uniformly, because
|Delta U|<=1 and GDC3 divided by r(v) is bounded.
The zeroth-order signed source therefore has the literal product
envelope C r(v), even though b_s can depend on every retained
parent/coefficient variable.

Put

    delta_r=int_source int r(v)|U(s,X_s,v)-I|dv.

Use |Delta U|<=|U(v)-I|+|U(v+w)-I| in GDC2. By GDC4 the weight
|r(v+w)-r(v)| is symmetric under (v,w)->(v+w,-w). The original q
is bounded by Lambda, so GDC3 applies to BOTH error terms. Hence

    ||R||_(total variation over source spacetime and velocity)
                                         <=C delta_r.    (GDC5)

This estimate retains the actual receiving error, rather than
substituting ordinary occupation at its incoming position.

## 3. Native eta_g fidelity pays the r error with a tail power

Let

    delta_g=int_source int eta_g(v)|U(s,X_s,v)-I|dv,
    M_source=int_source 1<infinity.

For R_v>=1, on |v|<=R_v the ratio r/eta_g=a_*/g is at most
C R_v^(1+sigma). Outside it, r has tail mass at most C R_v^(-sigma).
Using 0<=|U-I|<=1 gives

    delta_r<=C[R_v^(1+sigma)delta_g
                              +M_source R_v^(-sigma)].

Optimizing R_v, or taking R_v=1 when delta_g is not small, yields

    delta_r<=C M_source^(1-kappa)delta_g^kappa,
    kappa=sigma/(1+2sigma).                              (GDC6)

The fixed source mass is absorbed into constants in the subsequent
small-error bounds. If delta_g=0, monotone exhaustion gives delta_r=0.
This velocity-tail loss is explicit; the natural endpoint weight is
not discarded at no cost.

## 4. Both declared reference pieces vanish in global L2

For the ORIGINAL bounded row q and product receiver r, PCF7--15 apply
verbatim: r*nu_(>=rho)<=C rho^(-sigma)r, the coarse energy is at most
C rho^(-sigma)delta_r, and the fine-mark first-difference operator is
unchanged. The actual parent remains the SAME natural process and
satisfies ACP1. Thus, with terminal Student multiplication,

    ||proj_x g int_0^t S_(t-s)^* C_s^r ds||_2
        <=C delta_r^((1-sigma)/2)sqrt(log(e/delta_r))       (GDC7)

for small delta_r. The fixed factor 1/a_* is retained in C.

For R, the bounded product envelope in GDC2 and the checked WAC
zero-order estimate give, on every N>=2,

    ||P_N proj_x g int_0^t S_(t-s)^* R_s ds||_2
                        <=C N^(-1/2)(log(eN))^(3/2).      (GDC8)

Its total variation bound GDC5 gives independently the LOW-frequency
bound C sqrt(N)delta_r on a block of width O(N): the backward
semigroup applied to g(v)e^(ikx) has absolute value at most ||g||_infinity,
so the output Fourier amplitude is at most C delta_r at each t,k.
This argument uses the fixed finite time horizon and no spatial moment.

For delta_r<=1/2, split dyadic N at N_*=delta_r^(-1). Summing the
small-mass estimate below N_* and GDC8 above it, with a direct
|k|<=2 bound, proves

    ||proj_x g int_0^t S_(t-s)^* R_s ds||_2
             <=C sqrt(delta_r)(log(e/delta_r))^(3/2).     (GDC9)

The positive power difference absorbs the additional logarithm:
for each fixed sigma>0, the right side of GDC9 is at most a constant
times the right side of GDC7. Combining GDC1 and GDC6--9 gives

    ||proj_x g int_0^t S_(t-s)^*(C_s^g/g)ds||_2
       <=C delta_g^[sigma(1-sigma)/(2(1+2sigma))]
                                      sqrt(log(e/delta_g)). (GDC10)

Thus the literal ground-divided native cross source, followed by
terminal multiplication by g, is paid in the declared reference
output. It is not necessary to assume a bound on the FULL
instantaneous product-source Gamma U in this low-order case.

## 5. What exact actual Duhamel still contains

Let A^g=v partial_x+L^g be the actual natural generator, and let
A_q=v partial_x+L_q be the original generator. The full natural
ground identity is

    A^g F=g^(-1)A_q(gF)-V_g F,       V_g=L_q g/g.

If H(t)=int_0^t (Q^g_(s,t))^* C_s^g ds is the ACTUAL propagated
cross source and Z=H/g, then at a fixed classical stage its exact
forward equation is

    (partial_t-A_q^*+V_g) Z=C^g/g.                      (GDC11)

Expanding around the constant reference A0=v partial_x+a0 L0 gives

    Z(t)=int_0^t S_(t-s)^*(C_s^r+R_s)ds
          +int_0^t S_(t-s)^*
                     [L_(q-a0)^*Z_s-V_g Z_s]ds.          (GDC12)

GDC10 pays the first projected, terminal-g term. The second involves
the ACTUAL signed evolved Z and is not a product source. No ACP/PCF
estimate for it has been proved. Positivity of the original law
does not give a sign or a product domination for this signed cross
distribution. A killing factor, as in the recent HVR equation, is
retained in every leg and does not eliminate this remainder.

Moreover HVR's full commutator contains

    eta_g div_x j-v eta_g partial_x m

besides its collision term. After division by g these are
(r/a_*)div_x j-(v r/a_*)partial_x m, precisely as in WPG16.
They are not included in C^g and have not been absorbed into R.
Finally HVR tests the actual propagated commutator against its
current variance loss, rather than only a spatial terminal test.
The exact law, the full transport current and that loss-test
interface therefore remain necessary.

This note pays an explicit algebraic source component and records
the remaining actual equation. It does not assert a contraction
of GDC12, an HVR source-minus-square estimate, or target regularity.

## Source bindings

- PCF26 v1, 04313bd31886cab2982c16b73f21984c629cb22f:
  low-order first-difference bound and full Student coarse tail.
- GPE26/GWT26 v1 and their independent Fourier audit
  b4c7a1bc7a69296f96a3c50a041e7f272d06b52a.
- ACP26/WAC26 v1 and their independent Fourier audit
  9c23158b5f33beffff50ac11692d0086eb3fd655.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  same natural law, literal receiving fidelity and canonical drift.
- HVR v1, 39f5d7e13dbbb32466bbae912a7c1c5a05834c14, HVR22--26;
  WPG26 v1, 5c5a8185c805bdb999c3d2bec025b4dd2cc00d3e:
  retained actual propagator, product-reset transport commutator
  and exact natural ground conjugation.

The exact source division and reference consequence require a
written independent audit before checked status.
