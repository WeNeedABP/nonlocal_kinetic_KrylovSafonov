# Infinite aligned smooth-source activity with a finite positive clock

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: VSC.
Status: **auxiliary actual-law construction and coercive source ledger;
independent audit requested.** The positive current remains uncontrolled.

MQC gives finite quadratic likelihood cost despite an infinite added
source clock. SCS gives a self-consistent complete row whose source
pays its true smooth receiving refit. This note combines those two
properties and makes the positive SCS information clock integrable.
It does not infer a descendant score bound or discard a changing
observation-scale derivative.

## 1. The explicit scale choices

Use the same original actual TSC law, its immutable tag I, and its
predictable even multiplier k. Use either the stable SCS kernel, or
the finite-moment Student version in STP; fix that choice throughout.
All constants below are structural and may depend on this choice.

Let `chi:[0,infinity)->[0,1]` be continuous, equal to one on
`[0,1/2]` and zero on `[1,infinity)`. For `0<r<1` set

    l(r)=log(e/r),
    H(r)=r^(1/sigma),
    B(r)=B_0 l(r)^p,           p>0,
    R(r)=H(r)/B(r),
    f(r)=c_f lambda_* H(r)^(-sigma)=c_*/r,
    omega(r)=epsilon chi(r)/l(r),   0<epsilon<=1.           (VSC1)

For `r>=1`, extend H and B constantly and set omega=0. The source
rate f can be extended boundedly there; it has no effect on the tilt.
Choose c_f small and B_0 large enough for all SCS contraction and
subchannel bounds. At every r and physical prehistory solve

    q_r=k+omega(r)h_r[q_r]/nu,
    h_r[q]=f(r)p_(H(r))-L_(q,<=R(r))p_(H(r)).              (VSC2)

The pointwise SCS fixed-point argument is uniform in r. In particular,

    0<=h_r[q_r]<=lambda_* nu/2,
    int h_r[q_r]=f(r),
    k<=q_r<=Lambda_*+lambda_*/2,
    (1-delta(r))f(r)p_(H(r))<=h_r[q_r]
                         <=(1+delta(r))f(r)p_(H(r)),      (VSC3)

where, with `a=p(2-sigma)>0`,

    kappa(r)=C Lambda_* R(r)^(2-sigma)H(r)^(-2),
    delta(r)=kappa(r)/f(r)<=delta_0 l(r)^(-a),
    0<delta_0<=1/2.                                      (VSC4)

The scale derivatives are not used to derive VSC2. This is an
algebraic equation at each actual incoming history.

## 2. Three different clocks, with all constants retained

The added jump rate is `a_add(r)=omega(r)f(r)`. The quadratic
likelihood clock and the positive information clock are respectively

    V=int_0^1 omega(r)^2 f(r)dr,
    K=int_0^1 omega(r)kappa(r)dr.                         (VSC5)

The substitutions `u=log(e/r)` give

    int_0^(1/2) a_add(r)dr=infinity,
    V<=c_* epsilon^2,
    K<=c_* epsilon delta_0/a.                            (VSC6)

Thus the total added activity is infinite, whereas both V and K are
finite. The finite constant `1/[p(2-sigma)]` is retained; no assertion
of uniformity as sigma approaches 2 or p approaches 0 is made.
The terminal quadratic tail is bounded by

    V_tail(s)=int_0^s omega(r)^2 f(r)dr
                         <=c_* epsilon^2/log(e/s).       (VSC7)

The base h source has its own larger rate f. The total base rate,
added rate, quadratic clock, and positive information clock are not
identified with one another.

## 3. One whole past protocol on each diagonal

Fix a diagonal total time L. At physical time s<L use the actual
source channel `h_(L-s)[q_(L-s)]` of the original TSC row. Its count
`N^L` has deterministic compensator `f(L-s)ds` in the filtration
retaining the tag and the genuine physical history. Define

    M_t^L=int_0^t omega(L-s)[dN_s^L-f(L-s)ds],
    W_t^L=Ecal(M^L)_t,                  t<L.             (VSC8)

On every positive terminal floor this is an ordinary finite-channel
likelihood. Its exact second moment is

    E[(W_t^L)^2]
       =exp(int_(L-t)^L omega(r)^2 f(r)dr)<=exp(V).       (VSC9)

Here the source rate is deterministic even though the accepted mark
density depends on the actual history. The compensated square formula
therefore gives this equality, conditionally on either initial tag
as well. In particular both tag masses are preserved.

As t increases to L, the argument from MQC applies without change:
M^L converges in L2, and `sum omega(L-s)^2` over accepted events is
finite almost surely. Hence

    log W_L^L=M_L^L+sum_(s<L)[log(1+omega(L-s))-omega(L-s)]

is finite almost surely. The likelihood has a strictly positive
terminal value, is the L2 limit of W_t^L, and has expectation one.
There is NO asserted deterministic positive lower floor. In
particular one must not separately evaluate the infinite compensator
and infinite product at the terminal time.

For any fixed small s, the L2 terminal truncation estimate is

    E|W_L^L-W_(L-s)^L|^2
                    <=exp(V)[exp(V_tail(s))-1].          (VSC10)

The complete actual physical row on this tilted diagonal is q_(L-s).
Under it, the old h flag has intensity `(1+omega)h`. Thinning that
flag by `1/(1+omega)` realizes the h channel, while thinning by
`omega/(1+omega)` selects the ADDED channel of intensity omega h.
These are different marks of the same actual jumps.

As in MAS, the added even row consumes at most half the strict TSC
curvature margin. Consequently every diagonal law retains all AHB
raw-deficit, full-curvature, clipped variation and full-bracket
estimates, with uniform structural constants. They pass through the
terminal time by the actual likelihood and path limits. No comparison
with the original MRP law is asserted.

## 4. The exact copied source uses the same complete weighted row

At `(t,tau)`, use `L=t+tau`, and let rho be the joint future-copy
population under W_t^L. Write `b=rho_1/rho` and `r=rho-risk` below;
to avoid confusing this risk with the protocol variable, denote it
by `r_I(t,tau)` in formulas. Let G be the normalized TRUE h_tau birth
from this SAME weighted physical prior. Let

    P_i=rho_i*_v p_(H(tau)),
    r_P=Risk(P),
    Delta=r_P-r_I>=0,
    R_G=int G(b-beta_G)^2.                               (VSC11)

At each positive tau, G and P satisfy

    (1-delta(tau))P_i<=G_i<=(1+delta(tau))P_i.

The actual source in the original-row convention is

    omega(tau)f(tau)(G-rho).

Its exact immutable-tag information contribution is

    S=omega f[r_I-Err_G(b)].                             (VSC12)

Thus the SCS same-prior argument yields

    S<=omega kappa r_I
             -omega(f-kappa)Delta-omega f R_G.            (VSC13)

The full copied balance is

    D E(rho)=T_k+S=T_q,       D=partial_t-partial_tau.     (VSC14)

T_k is the weighted ORIGINAL-row residual current; T_q is the COMPLETE
row residual current. Source S is never added again to T_q.

There is no missing derivative of the earlier protocol. In coordinates
`(t,L)`, D is the physical derivative at fixed L, so the entire past
choice `s -> (R(L-s),H(L-s),omega(L-s))` stays fixed. The only current
source is the one in VSC12. This is one changing physical protocol,
not a replacement of the population at each observation scale.

## 5. A finite positive logarithmic debit and two retained coercive terms

For eta>0, the exact diagonal balance gives

    d_tau log(r_I+eta)=(T_k+S)/(r_I+eta).

On every interval `tau_0<=tau<=1`, VSC13 implies

    int T_k/(r_I+eta)d tau
       >=log[(r_coarse+eta)/(r_fine+eta)]-K
            +int omega(f-kappa)Delta/(r_I+eta)d tau
            +int omega f R_G/(r_I+eta)d tau.               (VSC15)

All quantities are evaluated at the actual physical time `L-tau`.
Both retained integrands are nonnegative. Their source rate has the
infinite total mass in VSC6, but their integrals are not asserted to
diverge: the mismatches may vanish. If an integral diverges in a
limit, VSC15 is used first at positive floors and then with its
extended lower-bound meaning. Separate original-current positive and
negative parts are not silently assumed integrable at zero copy.

The original complete-row smoothed tensor identity from SCS is still
valid POINTWISE at each tau, with R(tau), H(tau), and omega(tau).
It uses the exact same full weighted q tensor. It is not differentiated
with respect to those parameters in VSC15.

## 6. Native endpoints and signed spatial faces

At coarse horizon tau=1, the entire earlier protocol has omega=0.
Thus `W_(L-1)^L=1` and the coarse population is exactly the original
TSC population, including its actual physical time L-1. On
`L in [2,3]` it has the usual positive unit-copy risk floor.

The true zero-copy unlabelled limit is legitimate. On a fixed earlier
segment, the SCS contraction and the integral kernel formulas are
continuous in the positive parameters R,H,omega. A common source
marking of the original jump measure gives finite-floor likelihood
continuity. VSC10 then pays the remaining short terminal segment
uniformly. This is the same earlier-history/terminal-tail argument
as MQC, now with a history-dependent h of deterministic total rate.
The bounds in VSC3 and the explicit p_H formulas provide the required
local L1 continuity of the accepted density; no continuity of k in
physical state is used.

The uniform direct native q-law budgets and the actual path limit
give the fine physical predictor error `C D_alpha(3)`. After the
fixed-alpha zero-copy limit, the native pressure from the real fine
strip `[2-tau_0,3-tau_0]` and coarse strip `[1,2]` is therefore

    int_2^3 int_(tau_0(alpha))^1 T_q/(r_I+alpha^theta)
                  d tau dL>=theta log(1/alpha)-C,
                     0<theta<1.                           (VSC16)

No late physical endpoint is moved back to its launch time.

The full signed spatial-current comparison with the old TSC law also
retains the four MAS/MQC faces. Its total-variation parameter is at
most `sqrt(exp(V)-1)=O(epsilon)` on all physical/copy boundaries,
including the actual zero-copy unlabelled boundary. Thus the same
signed four-face bound is `4 sqrt(exp(V)-1)/a_sp` for the normalized
spatial functional with its fixed positive smoothing parameter a_sp.
The source preserves physical position, so its spatial projection is
zero. This controls a signed functional only, not its positive part.

## 7. Scope: what the infinite source clock does not supply

The construction now has simultaneously a complete-row tensor
identity, a strictly positive terminal likelihood, a finite second
moment, a finite positive logarithmic source cost, and the two true
coercive terms in VSC15. These are actual-law statements.

The smooth born current still has only the generic bound

    (T_q^(H))_+/r_P<=C/(H(tau)^sigma+tau)=C/(2tau).

It is not integrable at zero copy. Also P in VSC11 has a CHANGING
velocity-smoothing scale. Differentiating E(P) would add its full
`-H'(tau) partial_H E(P)` contribution in the D direction. The fixed-H
STP transport identity cannot be reused without this selection term,
and no sign or payment of that term is claimed here.

No positive-age descendant smoothing, terminal last-refresh label,
unobserved affine carrier, or normalized tensor telescope follows
from VSC15. The unrestricted mathematical target remains unresolved.

Frozen inputs: SCS `176e26ec590b4dd831d8177e4dd8cd16b7e81a69`;
MQC `021621f312450332d6b11667fe54fc8842ccb0a0`;
STP `4e9be74162b202664b30ab3cc0cda9405ffb64a2`;
MAS `52b04ca379551a62d9a52c362027edb4f80258ac`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
