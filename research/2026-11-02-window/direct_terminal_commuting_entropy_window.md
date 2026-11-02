# A terminal-centered commuting observation has the natural stable-order state budget

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: independent terminal-frame derivation and full-tail
justification of an actual entropy-window identity; audit requested. The diagonal birth term remains
unpaid. This is not an unrestricted occupation or Holder theorem.

Write sigma=2s in (0,2). The algebraic collision bound below needs only
the original increment evenness and stable UPPER bound. It does not
assume receiver symmetry, a fixed invariant weight, coefficient
regularity, or a finite upper mark cutoff.

## TCW1. One terminal frame and one fixed product observation

Fix a terminal physical time t and positive observation scales S,R.
For s<=t set a=s-t and put

    Y_s=X_s-a V_s,     Z_s^t=(Y_s,V_s).

The actual kinetic equation X'=V implies that Z_s^t has no continuous
transport term. An actual velocity jump w has phase increment

    ell_a(w)=(-a w,w).                              (TCW1)

This remains true for the symmetric-truncation convention, with the
same even predictable row and its zero annular drift. No finite first
moment of the large jumps is needed for this coordinate identity.

Observe Z_s^t through one fixed independent product rational kernel

    k_(S,R)(y,v)=q_S(y)p_R(v),
    p_r(z)=c_d r^3(r^2+|z|^2)^(-(d+3)/2),           (TCW2)

and use the same observation for both populations. In physical
coordinates this is

    (X_s+xi+a zeta, V_s+zeta),

where xi and zeta have densities q_S and p_R. Thus the observation
commutes exactly with free transport. At s=t its output is the ordinary
product position/velocity observation of scales S,R. The terminal frame
is held FIXED while differentiating in s.

Let m,n be the resulting smooth positive densities and r=n/m. Set

    H_a=R^(-1)+|a|/S,       psi(r)=(1+r)log(1+r)-r,
    F(m,n)=integral m psi(n/m).

For zero recent mass take F=0. The bounds below are local in time and
uniform over all positive S,R, over the ratio cap, and over the actual
history-dependent rows satisfying the stated even upper bound.

## TCW2. Derivatives and finite-shift bounds for every pair of priors

Differentiation in the direction ell_a(w) gives, for each unit mark
direction e,

    |D_(ell_a(e)) r| <= C H_a r,
    |D_(ell_a(e))^2 r| <= C H_a^2 r,

    |D_(ell_a(e))^2 log(1+r)|
                            <= C H_a^2 min(r,1).    (TCW3)

These follow by differentiating the two positive kernel convolutions
and using their bounded logarithmic first and second derivatives.
For every mark w the kernel has the two-sided shift moderation

    Omega_a(w)^(-1) k(z) <= k(z+ell_a(w))
                                      <= Omega_a(w) k(z),
    log Omega_a(w) <= C_d log(1+H_a|w|),            (TCW4)

after increasing the dimension constant. Consequently the same bound
holds for m and n, and the ratio r changes by at most Omega_a(w)^2.
In particular

    |log(1+r(z+ell_a(w)))-log(1+r(z))|
                              <= 2 log Omega_a(w). (TCW5)

There is no additive constant in (TCW4): the rational kernel's
logarithmic gradient proves the small-shift estimate, and the usual
polynomial ratio bound proves the large-shift estimate. Enlarging C_d
combines them into the displayed logarithm.

## TCW3. Signed state production with full stable tails

Write c_m,c_n for the observed ACTUAL state-generator contributions
of the two populations, before their births and deaths. They may use
different posterior rows because their history weights differ. Their
common structural upper and evenness bounds are sufficient. The state
contribution to the psi entropy is

    C_psi=integral log(1+r)c_n
                    +[log(1+r)-r]c_m.

Then

    C_psi <= C_(d,sigma) Lambda H_a^sigma N,
    M=mass(m), N=mass(n).                           (TCW6)

This is a SIGNED upper bound, not an absolute-value bound. For arbitrary
uncapped priors, define it by the generator pullback increment formula:
the positive part is bounded by the proof below, while the old large-mark
-r term is allowed to be minus infinity. Do not interpret a difference
of divergent integrals as the displayed pairing. In the actual finite-cap
scope TCW4, every term is finite, so this qualification disappears.

To prove it, split the actual marks at |w|=H_a^(-1). For the small
marks, pair w and -w in each actual row. The moderation is uniformly
bounded along the Taylor segment, so (TCW3) bounds the recent log test,
the old log test, and the old r test by

    C H_a^2 |w|^2

multiplied by their appropriate pullbacks of min(r,1) or r. Integration
against the recent population costs at most N. Integration against
the old population costs at most integral m min(r,1)<=N or integral mr=N.
Since

    H_a^2 integral_(|w|<=H_a^(-1)) |w|^2 nu(dw)
                                    = C H_a^sigma,

the small-mark contribution has absolute bound C Lambda H_a^sigma N.

For large marks, use (TCW5) for the RECENT logarithmic test. Its
contribution is bounded above in absolute value by

    C Lambda N integral_(|w|>H_a^(-1))
                                  log(1+H_a|w|) nu(dw)
       <= C Lambda H_a^sigma N.                    (TCW7)

For the OLD test keep its two terms together. The function
f_m(r)=log(1+r)-r satisfies -r<=f_m(r)<=0, so

    f_m(r(z+ell_a(w)))-f_m(r(z)) <= r(z).

Its old-population integral is therefore at most N times the large-mark
rate, which is C Lambda H_a^sigma. This proves the N-only version of
TCW6. In particular no polynomial moderation of a receiving r term is
needed, and integrability of |w|^2 times a large moderation factor is
not assumed.

## TCW4. Actual whole/recent populations

Use the actual finite selected A channel and its flags from WSA/TSE.
The whole weight is G=2-W, W=2^(-N_A), and the retained recent weight is

    alpha_h(s)=sum_(r<s, retained births)
                         b_r h^(-1)exp(-(s-r)/h).

Its source S_tr is a positive subsource of the actual whole receiving
source S_all. Pathwise h alpha_h<=G, so after every common observation

    0<=n<=m/h.                                     (TCW8)

The observed balance laws in the terminal frame are exactly

    partial_s m=c_m+S_all,obs,
    partial_s n=c_n+S_tr,obs/h-n/h.                (TCW9)

With the fixed finite channel intensity and time horizon, M and N are
bounded by fixed constants, uniformly in h. For example M<=2 and N is
bounded by the uniform expected birth rate.

For fixed S,R and a bounded time interval, the observed densities are
absolutely continuous as L1 functions. Indeed the L1 norm of a paired
kernel increment is bounded by C min(H_a^2|w|^2,1), whose stable integral
is finite. Births and the exponential death also have finite L1 rates.
On the cap cone TCW8, the two derivatives of the entropy perspective,
log(1+r) and log(1+r)-r, are bounded for each fixed h. The L1 chain rule,
or a positive regularization followed by this bound, therefore justifies
the entropy derivative. No unproved spatial trace or finite velocity
first moment is hidden in this step.

The old birth term has favorable sign because log(1+r)-r<=0. Moreover

    integral n log(1+r) >= F(m,n).

Consequently

    F'(s)+F(s)/h
       <= C H_(s-t)^sigma+B_(s,t)/h,
    B_(s,t)=integral S_tr,obs(s) log(1+r_s).        (TCW10)

Every observation in B_(s,t) is the SAME terminal-centered observation
used in F(s); it is not the exact-base source test from TSE.

## TCW5. The terminal exponential window

For 0<ell<=t, integration of TCW10 gives

    F(t) <= exp(-ell/h) F(t-ell)
       + C [h R^(-sigma)+h^(sigma+1) S^(-sigma)]
       + h^(-1) integral_0^ell exp(-a/h) B_(t-a,t) da.
                                                            (TCW11)

Here the state bound uses

    integral_0^ell exp(-a/h)(R^(-1)+a/S)^sigma da
       <= C_sigma [h R^(-sigma)+h^(sigma+1)S^(-sigma)].

The initial face is also explicit:

    F(t-ell)<=N(t-ell) log(1+1/h).                  (TCW12)

Thus ell/h need only grow enough to suppress that logarithm. There is
no requirement S>=ell R: polynomial growth of the shear factor in the
far past is integrated against the actual exponential death. For
S=hR, the state term is C h R^(-sigma). In particular R=h^(1/sigma),
S=h^(1+1/sigma) pays it with a uniform constant.

## TCW6. The precise remaining source debt

The generic compact-mark latent coupling and entropy variational bound
in `current_transported_source_relative_entropy.md` (SKL) give a birth forcing of the form

    h^(-1) integral_0^ell exp(-a/h) B_(t-a,t) da
       <= C [1+log(1+1/R)+log(1+h/S)].             (TCW13)

For these flags, the actual whole source is dominated by
(lambda_A/2) times the same compact-mark translate mixture of the old
measure, since W<=G. Apply SKL to that positive upper envelope, whose
incoming measure IS the old measure, and then use the nonnegativity of
log(1+r) to bound the actual selected source. This is only a source-test
bound; it does not replace any actual continuation law. The constant
depends on the fixed selected channel and masses. The terminal-centered
observation does not remove this logarithmic term.
At S=hR and R=h^(1/sigma), it is of order log(1/h), which is compatible
with the elementary cap. The stable lower bound has not yet been used
in TCW1--12; a universal contradiction cannot follow from them alone.

TSE proves an integrable positive birth budget at the EXACT physical
base after a fixed-parameter removal of its spatial observation. Its
carrier estimate N_h(E)=O(h) does not control N_h(E_r) at a prescribed
diagonal radius: the cap only gives

    N_h(E_r)<=O(h)+m(E_r\E)/h.

Therefore neither compactness of E nor a slowly chosen logarithmic
diagonal justifies replacing B_(s,t) in TCW11 by TSE's exact-base bound.
A next proof must pay this actual diagonal source term, or extract
additional lower-activity dissipation with a compatible source budget.
The finite-activity TBT diagnostic remains consistent with TCW11.

## TCW7. Comparison with the inherited resolution bound

After this calculation was written, a targeted summary/source check
located the already established
`../2026-11-01-window/stable_diagnostic_actual_student_resolution_bound.md`,
blob `02cce641b0bcf7146b4ce523d19f6e7eb9063287` (ASR), which was then
read in full. ASR2 already proves the N-only signed stable-scale state
bound for a fixed full-phase Student observation. Its ASR8/10 resolution
estimate has a LOGARITHMIC cost below S=hR and is stronger in that
respect than the power cost obtained by TCW11 alone. ASR also already
retains the logarithmic receiving-source debt at the natural scales.

Thus neither the stable exponent in TCW6 nor the unresolved source
forcing is a new discovery. The distinct content here is the exact
terminal-centered product-kernel chronology, direct exponentially
weighted shear estimate, and explicit L1-absolute-continuity argument
for full stable tails without a velocity first-moment assumption.
They give another proof/interface, not an improvement of ASR's
subscale resolution theorem or a new target solution.
