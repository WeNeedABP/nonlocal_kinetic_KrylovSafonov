# Native product cross forcing vanishes in L2 from fidelity when sigma is below one

Date: 2026-11-16 UTC. Author: `/root/native_information`.
Identifier: **PCF26**, version 1.
Status: complete candidate; independent audit requested.
Dimension one and 0<sigma<1. The actual source law is retained.
The post-source propagator is the DECLARED constant kinetic reference.
No conclusion is made for its replacement by the actual propagator.

GPE26 isolated an unpaid instantaneous product-source energy trace.
For the particular cross source here, below order one that trace can
be bypassed: coarse-mark energy is paid by literal receiving fidelity,
while the fine-mark reference output has a uniform positive-power
bound from the actual parent's oscillation clock. All full tails
remain, and the resulting output is genuinely L2, not merely B^0.

## 1. Exact source, native row and conclusion

Let (X_s,V_s) be the ACTUAL natural parent on a finite strip (0,H),
with finite total mass, satisfying ACP1's upper-activity assumptions.
The original observed birth past and immutable bit I are retained.
Use the native Student functions

    r(v)=c< v >^(-1-sigma),       g(v)=epsilon0 r(v),
    a_*=int r(v)g(v)dv,         eta_g(v)=r(v)g(v)/a_*.

The same physical natural row is

    Q_s(omega,v,w)=q_s(omega,v,w)g(v+w)/g(v),
    0<=q_s<=Lambda.                                      (PCF1)

For the actual native parent q is original-even and its canonical
natural drift is retained, so ACP1 holds. The coefficient in PCF1
may retain all parent history and depend arbitrarily on the fresh
velocity and mark. Let alpha_s be a nonnegative parent/source gate,
independent of the fresh receiver, with alpha_s<=A_max. The genuine
source has alpha_s=a_*, possibly with a bounded parent gate.

For one COMMON field 0<=U(s,x,v)<=1, define the literal source error

    delta=int_0^H ds E_parent[alpha_s int eta_g(v)
                                      |U(s,X_s,v)-I|dv].    (PCF2)

Define the bilinear cross source, keeping the same parent, row and U,

    <C_s,phi>=E_parent alpha_s int eta_g(v)Q_s(v,w)
            [U(s,X_s,v+w)-U(s,X_s,v)]
                         [phi(X_s,v+w)-phi(X_s,v)]dv nu(dw),
    nu(dw)=c_sigma |w|^(-1-sigma)dw.                    (PCF3)

Let S_h have backward generator v partial_x+a0 L_0, a0>0, with
symbol(L_0)=-|zeta|^sigma. Set

    F(t)=proj_x int_0^t S_(t-s)^*C_s ds.                 (PCF4)

There is a structural constant C such that, for every 0<rho<=1/2,

    ||F||_(L2((0,H) times R))
       <=C[rho^(-sigma/2)sqrt(delta)
             +rho^((1-sigma)/2)sqrt(log(e/rho))].         (PCF5)

Constants depend on the fixed parent mass, H, activity bounds,
a0, A_max and the displayed Student/source parameters. They contain
no coefficient derivative or field modulus. For 0<delta<=1/2,
choosing rho=delta gives

    ||F||_2<=C delta^((1-sigma)/2)sqrt(log(e/delta)).        (PCF6)

If delta=0, first let rho tend to zero in PCF5; then F=0.
The same assertions hold for a bounded signed relative label in
the cross source, with its bound in the constant.

## 2. The full coarse-mark energy is paid by the actual receiver

For rho<=1, the Student convolution estimate is

    int_(|w|>=rho) r(u-w)nu(dw)<=C rho^(-sigma)r(u).        (PCF7)

For rho<=|w|<=1 use r(u-w)<=C r(u) and the annular mass
O(rho^(-sigma)). For |w|>1, its Levy density is bounded by C r(w).
The elementary split into |w|>=|u|/2 and |u-w|>=|u|/2 proves
r*r<=C r, including bounded u by adjusting the constant. This
proves PCF7 on the ENTIRE receiving tail. The same bound holds
with g, since it is a fixed multiple of r.

Because I is binary and 0<=U<=1,

    |Delta_w U|^2<=|U(v)-I|+|U(v+w)-I|.                  (PCF8)

The exact source-weighted row is

    eta_g(v)Q_s(v,w)=r(v)q_s(v,w)g(v+w)/a_*.

For the first term in PCF8, PCF7 bounds its outgoing truncated
natural rate by C rho^(-sigma), uniformly in v. For the second,
change receiver to u=v+w and use PCF7 for r. In full,

    int_(|w|>=rho) eta_g(v)Q_s(v,w)|U(v+w)-I|dv nu(dw)
       <=(Lambda/a_*) int |U(u)-I|g(u)
                     [int_(|w|>=rho)r(u-w)nu(dw)]du
       <=C rho^(-sigma) int eta_g(u)|U(u)-I|du.

The parent gate is unchanged by this fresh-velocity substitution.
Integrating the actual sources therefore gives

    E_src^(>=rho):=int ds E_parent alpha_s
       int_(|w|>=rho) eta_g(v)Q_s(v,w)|Delta_w U|^2dv nu(dw)
                          <=C rho^(-sigma)delta.          (PCF9)

The full joint row eta_g Q_s is uniformly bounded, exactly as in
GPE12. Applying the independently auditable GLOBAL GPE trace to
this truncated bilinear source proves

    ||F_(>=rho)||_2<=C rho^(-sigma/2)sqrt(delta).          (PCF10)

This does not assert a bound on E_src over all small marks. The
actual receiving value, its color I, and the ordinary source error
PCF2 are the only fidelity terms used.

## 3. A first-difference reference estimate for arbitrary bounded labels

Here retain an arbitrary bounded probability receiver eta and an
actual parent satisfying ACP1. Let |b(s,omega,v,w)|<=M, with NO
evenness requirement. Consider the product source with test increment

    int eta(v)b(s,omega,v,w)[phi(X_s,v+w)-phi(X_s,v)]dv nu(dw).

At one spatial block N<=|k|<2N, N>=2, and one age band h~b_age,
write

    b_N=N^(-sigma/(1+sigma)),
    r_N=(1/4)N^(-1/(1+sigma)),
    D=N^sigma b_age^(1+sigma).

ACP's exact stopping-time/near-far source calculation, before its
physical-mark integration, gives for the ZERO-order reference map
with ANY constant receiver shift

    C M N^(-1/2)sqrt(log(eN))
           [1+sqrt(b_age/b_N)]exp(-cD).                  (PCF11)

The fixed horizon and receiver L-infinity/L2 norms are absorbed
in C. This is precisely ACP13--16. It was obtained by disjoint
OUTPUT time cells after the actual stopping count; overlapping
source cells were not asserted to be orthogonal.

For |w|<=1/(N b_age), the first-difference multiplier

    exp(i h k w)-1

has scaled-age Fourier coefficients bounded by

    C_L (N b_age |w|)exp(-cD)(1+|lambda|)^(-L).

Indeed the multiplier and each fixed number of its derivatives
in h/b_age are O(N b_age |w|) on the compact age band. The
age-Fourier argument in ACP10 preserves the same COMMON source
input before integration over lambda. The near-cone estimate has
the same factor by its pointwise bound. For larger marks use the
shifted and unshifted zero-order maps in PCF11. Their receiver
envelopes have unchanged L-infinity/L2 norms.

Minkowski in the actual physical mark therefore costs, on |w|<rho,

    I_rho(N b_age):=int_(|w|<rho) min(N b_age |w|,1)nu(dw)
       <=C min[(N b_age)^sigma,
                                  rho^(1-sigma)N b_age].  (PCF12)

The finite first small-mark integral is the EXACT point where
sigma<1 is used. It would be invalid to put a bounded Delta U
into the even-cosine second-difference estimate instead.

The source label may depend on w and the full parent path; its
bound is used before any mark integration. Thus no unproved
independence or frequency-routing simplification occurs.

## 4. Sum all ages and then all spatial blocks

Let

    gamma=(1-sigma)/(2(1+sigma))>0,
    R=rho N^(1/(1+sigma)),
    z=b_age/b_N.

The age sum in PCF11--12 is bounded by

    C M N^(-gamma)sqrt(log(eN))
       sum_(dyadic z) (1+sqrt(z)) exp(-c z^(1+sigma))
                                  min(z^sigma,R^(1-sigma)z).

Both series obtained by using either side of the minimum converge
at zero and infinity. Hence the small-mark output obeys

    ||P_N F_(<rho)||_2
       <=C M N^(-gamma)sqrt(log(eN))
                                  min(1,R^(1-sigma)).    (PCF13)

For N<=N_rho:=rho^(-(1+sigma)), this is at most

    C M rho^(1-sigma) N^gamma sqrt(log(eN));

for N>N_rho it is at most C M N^(-gamma)sqrt(log(eN)).
The spatial frequency blocks are disjoint, so Plancherel gives

    sum_(dyadic N>=2)||P_N F_(<rho)||_2^2
                     <=C M^2 rho^(1-sigma)log(e/rho).     (PCF14)

For |k|<=2 the direct test difference bound is
|exp(i h k w)-1|<=H|k||w|. The source time and receiver masses
are finite, so the corresponding low-frequency L2 norm is
O(M rho^(1-sigma)), which is smaller than PCF14's square root.
Thus

    ||F_(<rho)||_2
                <=C M rho^((1-sigma)/2)sqrt(log(e/rho)).  (PCF15)

This is a global operator norm for bounded first-difference labels.
In particular finite small-mark annuli converge strongly in L2
as their lower cutoff tends to zero. No B^0-to-L2 inference or
uncontrolled sum over separate mark optima occurs.

For PCF3, use the fixed receiver eta=r and the bounded label

    b=alpha_s q_s(v,w)g(v+w)Delta_w U/a_*.

Since alpha_s, q_s, g and Delta U are bounded, PCF15 applies with
structural M. The full natural row itself has not been replaced
by an even row; its exact product-weighted density was factored.
Combining PCF10 and PCF15 proves PCF5.

## 5. A terminal Student weight is also retained

For a terminal weight G(v) with

    G0=(2pi)^(-1/2)int|Ghat(xi)|d xi<infinity,
    G1=(2pi)^(-1/2)int|xi||Ghat(xi)|d xi<infinity,

put

    F_G(t)=proj_x[G(v) int_0^t S_(t-s)^*C_s ds].

The coarse-mark part is bounded by GWT26:

    ||(F_G)_(>=rho)||_2<=C G0 rho^(-sigma/2)sqrt(delta).

For the fine part, fix a terminal mode xi. Its exact physical
mark multiplier is exp(i(xi+hk)w)-1. Split it as

    exp(i xi w)[exp(i h k w)-1]+[exp(i xi w)-1].

The first term has PCF13--15, uniformly in xi, using the shifted
stable damping and age-Fourier estimates of WAC26. The additional
source phase exp(i xi v) and mark phase exp(i xi w) have modulus
one and remain part of the same source input. For the second term,
integrating |w|<rho costs at most C rho^(1-sigma)|xi|.
WAC's zero-order age sum on N>=2 is at most
C N^(-1/2)(log(eN))^(3/2), whose squared spatial block sum converges.
Its low frequencies are bounded directly on the fixed time strip.

Minkowski in xi therefore yields

    ||F_G||_2<=C {G0[rho^(-sigma/2)sqrt(delta)
                         +rho^((1-sigma)/2)sqrt(log(e/rho))]
                           +G1 rho^(1-sigma)}.           (PCF16)

The native Student ground satisfies G0+G1<infinity, for example
by its integrable zeroth and fourth derivatives. Choosing rho=delta
therefore gives the same vanishing power as PCF6 for G=g.

This is the terminal multiplication of the declared reference
output. As in GWT, division of an arbitrary source by g is a
different operation and must retain Delta(phi/g); it is not
identified with PCF3.

## 6. Exact native consequence and remaining obligations

NLA19 supplies PCF2 with delta<=C d_j for the normalized actual
first-source cohort and its genuine subsequent constant-rate
product sources, on the pre-reward strip. The immutable bit, original
birth coordinate, common harmonic field U_j and fixed later reward
remain unchanged. The source gate may retain the original history.
The first-source normalization is performed once on its positive
finite mass, not separately at each birth fiber.

ACP1 holds for the full natural parent with its canonical drift
and complete large tail. Conditional disintegration at a genuine
birth and translation of physical time preserve its structural
constants; Minkowski over the finite birth mixture gives the same
bound while retaining that observed coordinate.

Consequently the literal native cross term PCF3 propagated by the
constant reference has norm

    ||F||_2+||F_g||_2
           <=C d_j^((1-sigma)/2)sqrt(log(e/d_j)),
                                             0<sigma<1.   (PCF17)

This does NOT pay instantaneous full source Gamma U. It avoids
that premise only for this reference-output functional and only
below order one. Nor does it pay HVR's whole commutator: that has
transport terms and an actual nonproduct propagation defect, and
its ground division requires its own exact algebra. The result
is a constructive same-source reference payment, with the remaining
actual-propagator/source-current interfaces explicitly retained.

## Source and audit bindings

- GPE26 v1: 6116391306d809bcd4ca9ca05af353da2af6afb2.
- GWT26 v1: 235cad567b0e9a53700778a9426a9e8170ac92a0.
  Both independently audited in
  `audits/fourier_audit_global_product_energy_and_terminal_weight_trace.md`,
  b4c7a1bc7a69296f96a3c50a041e7f272d06b52a.
- ACP26 v1: f0afb7629eabfd7e0014ac1c54461452e41fb347,
  especially its actual stopping count and ACP13--16.
- WAC26 v1: d89891e5ef50ea1f6d5e476b1d2d5b5c760740e1,
  exact terminal-mode damping and zero-order age sum.
- NLA v2: a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  NLA10, NLA18--22, literal source/fidelity and same-law harmonic field.
- WPG26 v1: 5c5a8185c805bdb999c3d2bec025b4dd2cc00d3e,
  exact HVR ground-conjugated commutator and its remaining terms.

The new first-difference cutoff estimate, complete-tail Student
energy substitution and their native composition require a separate
written independent review before checked status.
