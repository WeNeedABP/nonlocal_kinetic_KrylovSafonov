# HTF32: an actual posterior feedback inside a hinge-safe row tube

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: fixed-classical-stage actual-law theorem, simultaneous native
source preservation, and an exact same-history current gain. The gain
is not proved to pay the complete endpoint regret.

SAC28 already observed that a strict absolute-curvature reserve permits
a small change of row. RAH32 extends that reserve to every expanded RAW
hinge in RHI. Here the freedom is realized by a genuine common posterior
feedback, retaining the whole original folded row outside one controlled
annulus. Unlike a replacement by a constant row, its source has no inner
cutoff or far-tail replacement debit. The current comparison uses the
feedback law's OWN actual marginals on both sides.

## 1. Frozen inputs and one simultaneous source tube

Read dependencies: RAH32,
`native_raw_hinge_curvature_and_endpoint_test.md`, blob
`76d42e6b4b5b5b293dc52360addcb9c0d4610fbc`, independently audited
with PEB in `alternative_audit_polynomial_endpoint_and_raw_hinge.md`,
blob `f125d821835111dade0e0a57d637b0efbc9b0f43`; RHI28 and its
audit as cited there; CPB v2, source
`9c264371414cff9e6206dfe9c9abb6c36147c00d` and audit
`790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`; and the complete PFC32
construction, current source
`1564ce77441c9849912e893879daee284b4f9298`, with independent audit
`56ad99749692b77da0625adcb0133a7f349f3af6`.

At one fixed classical stage write q_F for the already selected CPB
folded row and W for its original classical raw field. Put

    ell=lambda/2,  u=Lambda+lambda/2,
    H=min(W,1-W),  A_f=int |delta_w^2 f|nu(dw),
    R_fold,w=s(W)delta_w^2 W-delta_w^2 H>=0.

The ORIGINAL pointwise/Tanaka source statements are

    (T+L_(q_F))H
       <=-(lambda/4)(A_W+int R_fold nu)+e_j,
    (T+L_(q_F))A_a>=c_h A_(A_a)-e_j/delta
             for EVERY a in J_dec=[-eta,delta+eta],
    A_a=delta^(-1)dist(W,[a,a+1-delta]).              (HTF1)

The constants and the exact RHI smallness assumptions are those of
RAH32; c_h>0 is structural and c_h<=lambda/16. Every original mark
and true receiving value is retained. The source is not an assertion
about an arbitrary row merely because it has the same ellipticity.

Choose once

    0<r_*<=min(c_h,lambda/8).

For ANY even row q' with |q'-q_F|<=r_* pointwise, the paired operator
convention gives |(L_q'-L_qF)f|<=r_* A_f/2. Since
A_H<=A_W+int R_fold, it follows simultaneously that

    (T+L_q')H
       <=-(lambda/8)(A_W+int R_fold nu)+e_j,
    (T+L_q')A_a>=(c_h/2)A_(A_a)-e_j/delta
                         for EVERY a in J_dec.       (HTF2)

No optimization over a, phase, mark, or time changes these inequalities.
In particular the SAME tube works for every actual output decision.
It is unnecessary to choose a different admissible row for different
hinges. The tube still has lower row ell-r_*>0 and structural upper
row u+r_*.

All native estimates later used must be re-established on the actual
q' law from (HTF2), the original deterministic range barriers, and its
upper stable moment bound. They are not transferred from the occupation
of q_F. The folded source in (HTF2) is precisely the input paying the
original raw paired curvature and fold remainder on that new law.

## 2. A full baseline from a finite-channel change of measure

Fix compact phase support chi_z and a smooth even mark cutoff chi_w,
supported in rho<|w|<R, where 0<rho<R<infinity. Let

    chi(t,z,w)=chi_z(t,z)chi_w(w),  0<=chi<=1,
    q_-=q_F-r_* chi.                                 (HTF3)

This baseline keeps the full original q_F row on every uncontrolled
mark. Its actual common strong Markov family can be constructed from
the already selected CPB family. On a finite physical horizon use the
likelihood

    Likelihood_t=product_(s<=t, controlled jumps)
             [q_-(s,Z_(s-),Delta V_s)/q_F(s,Z_(s-),Delta V_s)]
          *exp[int_0^t int r_* chi(s,Z_s,w)nu(dw)ds]. (HTF4)

There are only finitely many controlled jumps almost surely. Every
ratio is in [1-r_*/ell,1]. The stochastic exponential is bounded by
exp(r_* nu{rho<|w|<R}t), hence is a true uniformly integrable martingale.
Its expectation is one, and it is strictly positive. The finite-channel
compensator calculation changes exactly q_F to q_- and leaves all other
marks unchanged. The finite-annulus compensation drift is zero because
the changed row is even; no hidden velocity drift is introduced.

The likelihood is a multiplicative functional of the common physical
state and its marks. Conditional future likelihoods have expectation
one. Thus the changed family is still one Borel strong Markov family,
chosen before initial tags. This conclusion does not require uniqueness
of the original CPB martingale problem.

Augment this baseline by the original immutable bit, its live/exit flag,
and any stored postexit label required for bookkeeping. All true box and
first-gray exits are computed on the actual path, including the actual
postjump receiver. This gives a genuine augmented baseline kernel S.
The physical row does not read the individual tag or flag.

## 3. A concrete regularized power decision on each candidate prior

Fix a positive age interval [h_f,H], a nonnegative integrable weight
omega_t(h) with uniformly finite total weight, and Q>2. Let K_h be a
strictly positive causal observation density satisfying the fixed-stage
PFC boundedness and polynomial-moment hypotheses on this age interval.
The hard-cap family satisfies them. Any complete-current use still
requires its own actual commutator and full-tail passage.

As in PFC choose the EXTERNAL auxiliary constant-row prior nu_t,
started from a smooth positive polynomial density, and put

    R_(t,h)=K_h*nu_t.

It has its own exact constant-row equation and the fixed-parameter
polynomial lower bound R_(t,h)(y)>=c(1+|y|^2)^(-m). It is not falsely
declared to follow the real feedback row.

For a candidate probability M on the augmented state let mu^live_M be
its unnormalized live phase marginal. Put

    l_a(z)=c_Q A_a(W(t,z))^Q,  c_Q=2^(Q-1),
    phi(a)=1+[(a-delta/2)/delta]^2,
    Qtilde_(M,a)(t,y,h)
       =int K_h(y-z)l_a(z)mu^live_M(dz)
                      +epsilon_o R_(t,h)(y)phi(a),
    a_M(t,y,h)=argmin_(a in J_dec) Qtilde_(M,a).      (HTF5)

The deterministic output term is explicit and epsilon_o>0. It adds
no per-particle loss and does not change a literal zero gray receiver.
It does add a real face/current contribution to the total functional;
that contribution is retained below. The Q>2 power makes the cost C2
in a at the hinge endpoints. The positive output term supplies strict
convexity at least 2epsilon_o R/ delta^2, so the optimizer is unique
and jointly Borel, including boundary minimizers.

At this fixed classical stage W is globally bounded. Strong convexity
and the variational inequality for a constrained minimizer give

    |a_M(t,y,h)-a_N(t,y,h)|
        <=C_(j,Q,delta,eta) epsilon_o^(-1)(1+|y|^2)^m
                                                   ||M-N||_TV. (HTF6)

Indeed the difference of the first derivatives of the real cost is
bounded by a fixed sup norm of K_h and of the loss derivative times
the live-marginal total variation. Divide by the displayed strong
convexity bound and use PFC's polynomial lower bound. No conditional
phase density or pointwise continuity of a Radon--Nikodym derivative
is required.

## 4. The exact same-output physical current coefficient

For each original state z and paired mark w define

    c_M(t,z,w)=int_(h_f)^H omega_t(h) int dy {
       K_h(y-z-D_0w) l_(a_M(t,y,h))(z+D_0w)
      +K_h(y-z+D_0w) l_(a_M(t,y,h))(z-D_0w)
      -2K_h(y-z) l_(a_M(t,y,h))(z) } dh.             (HTF7)

The output decision is frozen while evaluating each physical sender
and BOTH genuine original receivers. A receiver that leaves the live
set is still assigned its full raw value in this BEFORE-REMOVAL
coefficient; its actual loss is then subtracted once in the true
receiving ledger. Replacing it by zero inside HTF7 would change the
current and invalidate the source comparison.

The coefficient is even in w and Borel. For fixed nonzero w and
controlled compact z it is bounded. Equations (HTF6), the bounded
fixed-stage loss derivatives, and the polynomial moments of K_h give

    sup_(controlled z,w)|c_M-c_N|<=C_*||M-N||_TV.     (HTF8)

All constants may depend on j,Q,h_f,epsilon_o,rho,R and the phase
cutoff. They are used only for fixed-stage existence. The physical
row uses the unconditioned actual live marginal through a_M; it does
not read an individual entrance color or a future acceptance event.

Let r(w)=min(|w|^2,1) and fix epsilon_c>0. Set

    psi_M(t,z,w)=c_M/sqrt(c_M^2+epsilon_c^2 r(w)^2),
    q_M=q_F+r_* chi psi_M.                           (HTF9)

This is one common state-only even row within the tube (HTF2).
On the controlled annulus r(w) has a fixed positive lower bound, so
(HTF8) gives the integrated TV-Lipschitz excess-rate bound required
by PFC. The coefficient also makes sense at c_M=0, where psi_M=0.

## 5. A positive renewal fixed point realizes its own posterior

Relative to q_- in (HTF3), the excess in (HTF9) is

             q_M-q_-=r_* chi(1+psi_M) in [0,2r_* chi].

Use proposals of rate Gamma=2r_* nu{rho<|w|<R}, the normalized stable
mark distribution on that annulus, and acceptance probability
chi(1+psi_M)/2. Accepted proposals use the actual receiving update,
including the first-gray and first-box flags; rejections leave the
augmented state unchanged. Call the proposal kernel J_(M,t).
By (HTF8), M->M J_(M,t) is TV-Lipschitz with a finite fixed-stage
constant.

The exact positive renewal equation is

    M_t=e^(-Gamma(t-t0)) S_(t0,t)M_t0
        +int_(t0)^t Gamma e^(-Gamma(t-s))
                       S_(s,t)[M_s J_(M_s,s)]ds.    (HTF10)

The PFC contraction proof applies verbatim on sufficiently short
intervals, then concatenates them over the finite horizon. It needs
only a Borel Markov baseline and its contraction on finite signed
measures; the baseline need not be additive or have a density.
Every iterate is a positive probability flow. Conditional interlacing
with the deterministic solved flow M_t gives an ACTUAL common-row
law whose marginals solve the same renewal equation, hence equal M_t.
Thus its posterior optimizer in HTF5 is its own actual optimizer.

All original small and far marks remain in the full baseline. No
inner cutoff is being sent to zero in the physical equation, and no
finite-annulus surrogate is called the actual full law. The controlled
annulus limits only the admissible feedback change. Stops are computed
from this actual law, not through a weak exit-time limit.

On the resulting law, (HTF2) and the convex jump/Tanaka formula give
the source super/submartingales with every true receiving value. The
usual upper stable maximal estimate, the unchanged original range
barriers, and this NEW folded source reproduce the needed fixed-strip
raw curvature, fidelity and overshoot controls. Their structural
constants may change with r_* but not with the posterior selection.
This is a reproof from pointwise source plus actual-law moments, not
use of old q_F occupation estimates.

## 6. An exact nonnegative gain on one actual marginal history

Freeze the actual M_t just constructed, hence also its decisions a_M,
its source, and its true receiving populations. In the full causal
current, the difference between using q_M and using q_F at THIS SAME
frozen history is exactly

    Gain_t=(1/2)int mu^live_t(dz)int
                            (q_M-q_F)c_M(t,z,w)nu(dw).

All material and explicit observer terms are the same in this algebraic
comparison. Thus

    Gain_t=(r_*/2)int chi c_M^2/
                          sqrt(c_M^2+epsilon_c^2 r(w)^2) dmu^live nu
       >=(r_*/2)int chi |c_M|dmu^live nu
                         -C_nu r_* epsilon_c/2,       (HTF11)
    C_nu=int min(|w|^2,1)nu(dw)<infinity.

The lower bound uses x^2/sqrt(x^2+a^2)>=|x|-a and live mass<=1.
It has no divergent controlled-annulus count. Integration over physical
time gives the same actual-history gain with error at most
C_nu r_* epsilon_c T/2.

This is NOT a comparison to the law that would have evolved under q_F.
The expression called its q_F current is evaluated with the feedback
law's SAME M_t and SAME output decision. The original deterministic
q_F source inequalities remain available at those original senders,
so their Fenchel/native decomposition can be performed there without
changing the occupation measure.

For a causal observer with endpoint row b_h, retain the complete
before-removal identity LHE3, and its actual endpoint decision regret
and full original-row Fenchel term. Equation (HTF11) adds to that
same-output identity a proved nonnegative improvement. If the
deterministic output term in HTF5 is included in the functional, its
own auxiliary constant-row current and all its time/age faces must be
included explicitly. It is not part of the gain, and it is not free.
Equivalently keep its exact derivative as a separate known term.

The padding version of endpoint regret uses the TOTAL candidate
Qtilde_a and is nonnegative by the same change of output variable as
LHE8. Moving only the real part into that identity leaves the explicit
auxiliary endpoint term; either accounting is valid if done once.

## 7. The remaining same-history inequality

The concrete question is now whether the actual gain (HTF11), together
with the original native/Fenchel reserves, bounds the endpoint regret
and any retained kernel residual after integration over ordinary
physical times and prospective ages. Every term in that question is
on the one constructed history and uses its own output minimizer.

No such inequality is proved here. In particular, the sign maximizer
cannot be said to pay a positive endpoint regret merely because it
maximizes a linear current: the admissible tube has finite structural
width, and c_M can have cancellations after output integration. A
quantitative lower bound for the ACTUAL integrated |c_M| against the
remaining deficit is required. The finite-annulus and output-regularizer
parameters must also be chosen before the relevant native limits; the
fixed-stage existence constants alone give no permissible joint limit.

The usable advance is exact: simultaneous raw-hinge and folded native
sources survive this common posterior feedback at no extra conflict,
core, or tail source price, and its precise current gain is now an
actual-law quantity rather than a formal optimization over frozen
unrealized priors.
