# Pay the local absolute spatial flux in the actual source system

Date: 2026-10-30. Author: `/root/fixed_cutoff`.
Status: complete bounded-test lemma and application to RTE; independent
audit requested. This is the nonstationary version of the local-flux
test already used in SOA, `scalar_stationary_kinetic_ou_spatial_ac.md`.
It is a prerequisite payment, not a new communication theorem.

## LFX1. Any actual law, every stable order

Let X'=V on [0,T], with arbitrary initial phase probability and no
continuous velocity martingale. Its stable component has zero
symmetric-truncation drift and a predictable even jump multiplier
bounded above by Lambda times |w|^(-d-sigma), 0<sigma<2. A separate
UNCOMPENSATED receiving reset generator, of arbitrary receiving kernel
and total rate at most Q, is allowed. Then, for every finite R,

    E integral_0^T 1_(|X_t|<=R)|V_t|dt
                    <=C_(R,d,sigma,Lambda)[1+(1+Q)T].   (LFX1.1)

No initial velocity or position moment, stable large-jump first moment,
or phase density is required.

To prove this, fix a unit coordinate direction e. Choose a bounded smooth
monotone function Phi_R with 0<=Phi_R'<=1 and Phi_R'=1 on [-R,R], and
set

    psi(r)=r/sqrt(1+r^2),
    F(x,v)=Phi_R(e.x)psi(e.v).

All velocity derivatives needed by the stable generator are bounded.
The stable collision generator of F is uniformly bounded: for small
marks use its bounded second velocity derivative and increment evenness;
for large marks use boundedness of F and finite large-mark intensity.
The additional reset generator is bounded by 2Q||F||_infinity, regardless
of the receiving velocity distribution.

Since r psi(r)>=|r|-1 and Phi_R'>=0,

    v.grad_x F=Phi_R'(e.x)(e.v)psi(e.v)
                         >=1_(|e.x|<=R)|e.v|-1.          (LFX1.2)

Apply the actual compensated test identity stopped in a compact phase
region. Its endpoint difference is at most 2||F||_infinity, while the
collision terms have the preceding deterministic bound. Thus the
expected stopped integral of the nonnegative quantity on the right of
(LFX1.2), after adding one, is uniformly bounded. Conservativity and
cadlag velocity/continuous position let the compact stops increase to T.
Fatou gives the same bound without the stop. Applying this to all
coordinate directions, and using |V|<=sum_i|V_i| together with
{|X|<=R} subset {|X_i|<=R}, proves (LFX1.1).

## LFX2. Finite actual old-plus-birth populations

Suppose a phase population beta on [s,T] is the positive sum of an old
initial cohort of finite mass M_s and actual birth continuations from
a finite source of total mass L_source. Each continuation satisfies
LFX1's characteristics, with the same bounds. Integrate (LFX1.1) in
the initial and birth measures. This gives

    integral_(s<=t<=T, |x|<=R) |v| beta(dt,dx,dv)
       <=C_R (M_s+L_source)[1+(1+Q)(T-s)].              (LFX2.1)

In particular the spatial velocity flux J=integral v beta(dv) is a
locally finite vector measure, defined by absolute integration, and not
by a principal-value convention. For the normalized recent cohort
delta C_delta<=beta, its local absolute flux is at most delta^(-1)
times the left side of (LFX2.1).

The fixed OBS/CVR bounded-self-source population has precisely such a
finite old-plus-birth representation: lambda=a m with bounded a on a
finite horizon and finite population mass gives finite total source.
Thus the local-flux premise of RTE1 is paid for that concrete system,
including its actual age-endpoint identity. No global first moment or
boundary flux at spatial infinity is asserted.

This estimate does not control the entropy commutator
(K-rJ).grad log r, the signed aged-source logarithm, or any zero-smoothing
trace. Those remain the unresolved obligations in RTE3--6.
