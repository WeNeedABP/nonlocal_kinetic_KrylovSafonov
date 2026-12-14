# Independent audit of FOC37: Osgood closure with small H errors

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/root_filtered_osgood_closure_with_small_errors.md`,
exact Git blob `b8b3810dff8cce5720a83875cf314c693b0aae94`.
Verdict: **NO_GAP_FOUND in the conditional closing criterion**.
The COMPLETE current premise O2 is unproved; this audit does not
turn component estimates or optimizer existence into that premise.

I read the full candidate and independently audited FBO37 and FSL37,
including their exact native endpoint and fixed-stage actual-law scopes.
The proof below requires their same actual history, fixed terminal,
fixed observer rule and literal source/receiving conventions.

## Fixed filter and scalar comparison

FBO's coarse loss is O(1/L), so a sufficiently large finite L_0 can
be chosen FIRST. Its positive coarse constant and its fine constant
c_L may depend on that fixed level. Nothing in the endpoint proof
requires L to increase with H. For H eventually above 2L_0, the
native cap construction and legal stage order remain available.

For Y=1+log(M_0/x), omega(x)=xY^beta has

    omega'(x)=Y^(beta-1)(Y-beta)>0,
    omega''(x)=-beta x^(-1)Y^(beta-2)(Y-beta+1)<0

on the stated range. Thus adding the ACCUMULATED nonnegative error
B_H to F_H yields Z=F_H+B_H with
dZ>=-A tau^(-1)omega(F_H)dt>=-A tau^(-1)omega(Z)dt.
The second inequality has the correct direction. The range is valid
because the selected error bound is eventually at most one and M_0
was chosen for F_H+1.

While Z>0, the exact differential inequality for
Y_Z=1+log(M_0/Z) is dY_Z<=A tau^(-1)Y_Z^beta dt.
Integrating its (1-beta) power proves O4, using the coarse lower
bound to control the initial Y_Z from above. Positive jumps from
the accumulated error only decrease Y_Z and improve this upper
bound. Continuous BV versions follow by the usual scalar chain rule
or monotone-error smoothing. Since integral_0 dx/omega(x) diverges
for beta<1, the supersolution cannot reach zero prematurely.

The final subtraction is exactly B_H(t)<=e_H. It would be incorrect
to subtract a signed error from an Osgood integrating factor as though
the equation were linear; this source does not do so.

## Logarithmic terminal age and limit order

At epsilon_H=(log H)^(-k), O3 is
C H^(-delta)(log H)^(b+km). The comparison lower bound is at least
exp[-C(1+log log H)^(1/(1-beta))]. For every fixed beta<1, the
latter exponent is o(log H), so the additive error divided by the
lower bound tends to zero.

The actual native fine upper bound has exponent
-c_L(log H)^(k/sigma). Every positive power of log H dominates
every fixed power of log log H. Thus that upper bound also divided
by the same positive lower bound tends to zero. The possible smallness
of c_L does not change the limit, because L_0 was fixed before H.
This proves the contradiction under the COMPLETE premise O2--O3.

All implementation parameters, including the positive terminal age
used for a finite-band selector, must be prescribed before its law
is constructed; the estimate is then assumed uniform on the selected
bands. The argument does not choose a new optimizer after seeing a
realized observer or a first zero. With no additive error, fixed L
and finite A permit the simpler terminal limit directly.

The natural beta=sigma/2 lies strictly below one for the entire
declared range 0<sigma<2. This expands the CLASS of sufficient
current estimates; it does not establish any member of that class.
The source correctly retains the feature/kernel mixed term and the
need to pay the actual removed copy without spending a physical tail
twice. No correction to the frozen candidate is requested.
