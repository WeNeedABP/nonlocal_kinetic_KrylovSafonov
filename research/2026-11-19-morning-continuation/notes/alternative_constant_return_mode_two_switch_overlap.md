# An exact constant return mode gives two-switch spatial overlap

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **CRM32**, version 1.
Status: proved one-dimensional common switching-law lemma and a
conditional source-weighted consequence. Installing such an exact
constant mode in the native source construction remains unproved.

This is an addendum to CIS32,
`alternative_common_transverse_injection_singular_flow.md`, frozen
`92e89e78aaab82ff928c4a5a5fa19e8748f537f7`. CIS shows that one common
Borel semiflow can make an entire continuously injected transverse
population singular. Returning to a constant mode avoids that issue
by preserving the coordinate randomized at the second receipt.

## 1. One common law and a common-region hypothesis

Consider two modes, denoted 0 and 1. Mode 0 has exactly the constant
spatial drift b. Mode 1 has a Borel selected semiflow whose paths obey

    b+a <= dX/dt <= b+A       almost everywhere,
    0<a<=A<infinity.                                      (CRM1)

Use the same mode fields and selections for all starts. Switches
0->1 and 1->0 have fixed positive rates q0 and q1. Start both laws
at time zero, in mode 0, at spatial positions x0 and x1. Let T>0 and
choose an open interval J with

    closure(J) subset (max(x0,x1), min(x0,x1)+a T/2).       (CRM2)

In particular such a J exists if |x1-x0|<a T/2. All fields are
assumed to be available on the compact region reached through time T;
the lemma does not remove any source-box exit by declaration.

For each i and every t in [3T/4,T], its FULL spatial law dominates

    Law_i(X_t)(dx) >= c_T 1_(J+bt)(x) dx,
    c_T=(q0 q1 T/(4A)) exp[-max(q0,q1)T].                 (CRM3)

No derivative in the initial point of the mode-1 flow is required.
In particular no such Jacobian is bounded, canceled, or assumed to
exist.

## 2. The genuine two-receipt calculation

Restrict the actual switching experiment to histories whose first
receipt time tau lies in (0,T/4), whose second receipt is s, and
which have no third receipt before observation time t. Until tau,
mode 0 gives X_tau=x_i+b tau. During the mode-1 leg use the coordinate

    Y_s=X_s-b s.

It starts at x_i and has derivative in [a,A]. Thus s->Y_s is
strictly increasing and bi-Lipschitz on that leg. For every y in J
there is a unique receipt time s=s_i(y,tau), and

    0<s-tau< T/2,       s<3T/4<=t,
    ds/dy>=1/A almost everywhere.                         (CRM4)

After the second switch, the constant mode preserves Y exactly.
Therefore the final position is X_t=y+bt. The exact two-switch
density in (tau,s), including the no-third-switch event, is

    q0 q1 exp[-q0 tau-q1(s-tau)-q0(t-s)] d tau ds.

It is at least q0 q1 exp[-max(q0,q1)T] d tau ds on the selected
histories. Apply the ordinary one-dimensional bi-Lipschitz change of
variables s->y in (CRM4) and integrate tau over its full interval of
length T/4. This proves (CRM3).

The randomization comes from the second true receipt along a strictly
monotone physical path, followed by a mode which preserves the new
coordinate. It is not a density assertion for a first-switch endpoint
under a rough target flow. The proof even permits different mode-1
selected paths for the two starts; the same constant return mode and
the fixed transverse bounds are the decisive hypotheses.

Integrating (CRM3) in observation time gives a common spacetime
component of total mass at least

    m_T=c_T |J| T/4>0.                                   (CRM5)

The component is supported on the genuine moving strip
{3T/4<t<T, x-bt in J}. It retains the observation time.

## 3. Nonnegative native heights would preserve this component

The following consequence is abstract; its source hypotheses must
belong to the SAME actual switching laws above. Suppose nonnegative
own heights H_i(t,Z_t), i=0,1, satisfy

    E_i H_i(t,Z_t)<=H_i(0)+A0 t,       0<=t<=T.             (CRM6)

Define own weights g_i=exp(-theta H_i) for a testing theta>0.
Let lambda_i be the time-retaining spatial occupation of g_i under
the law started at x_i. Since 1-exp(-theta h)<=theta h,

    (mu_i-lambda_i)([0,T]xR)
       <=theta[H_i(0)T+A0 T^2/2],                        (CRM7)

where mu_i is the unweighted spacetime occupation. The common measure
in (CRM5) can lose at most the sum of these two deleted masses.
Consequently

    |lambda_0 wedge lambda_1|
       >=m_T-theta[(H_0(0)+H_1(0))T+A0 T^2].             (CRM8)

At two zero births choose theta>0 small enough that theta A0 T^2
is less than m_T/2. This leaves a strictly positive common component.
No equality between a testing theta and a theta used to construct a
posterior law is required if the law already preserves the original
field drift and supplies (CRM6) for every testing theta.

This matches the logical scope of ZDH32, frozen
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`: its own normalized heights
have zero births and bounded expected source on any already
constructed ODP law up to the honest source stop, and its exponential
tests may use any fixed theta. In that specialization apply the height
estimate to the stopped paths and subtract the bounded-weight loss of
the actual source-exit event from the spacetime common component.
ZDH's growing-box moment bound makes this exit loss vanish in the
classical j limit; no unrestricted post-exit height estimate is used.
If such a law ALSO admitted the exact mode geometry of Sections 1--2
and the full original receiving estimate of ZDH16, (CRM8) would
contradict that estimate as alpha decreases to zero. One first fixes
the actual mode parameters and T, then a small testing theta, then
takes the native alpha limit. The lower bound does not need to hold
uniformly as theta tends to zero.

For an untagged two-point initial mixture with probabilities p_i>0,
the untagged g_i-weighted measure contains p_i times its own-tag
weighted measure. Thus its common part is at least min(p0,p1) times
the lower bound in (CRM8). This elementary restriction does not
assume the analysis label enters the law.

## 4. The exact native gate remains

BPM/CSF's selected velocities range in separated balls but do not
give one EXACT constant return drift. The velocity-only Moreau law
has an actual full stable velocity process; replacing it by a frozen
finite mode discards a source-bearing part of its generator. Nor does
small pathwise drift error supply (CRM3): it gives only closeness to
a density and may still leave singular, disjoint measures.

Accordingly this lemma does not close the native spatial-occupation
problem. It identifies a concrete sufficient change in the source-law
construction: one exact constant return mode, plus a genuinely
transverse mode and the same original zero-birth receiving ledger.
The known uncontrolled localization/source costs of installing that
mode must still be paid.
