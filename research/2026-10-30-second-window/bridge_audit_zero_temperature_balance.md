# Independent audit: the zero-temperature diagonal balance

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Frozen source: `clock_zero_temperature_diagonal_balance.md`, git blob
`394bc06400f4281238080fa26705c73e44069b5f` (ZTD).
Status: **NO GAP FOUND in the exact regularized balance and its scope.**
The critical coefficient was independently reconstructed before reading
the completed source. This is an obstruction to the proposed automatic
absorption step, not a resolution or a counterexample to the target.

## 1. Terminal derivative and physical source are different

All comparisons must keep the same complete non-A clock as a static
label, and the same fixed observation gamma_e^x p_R^v. With theta=0 the
future Gaussian covariance does not contribute a heat derivative.
The actual terminal Doob populations have diagonal derivatives

    partial_t n_s^t=(S_in-n_s)/h,
    partial_t m_s^t=S_old,in.

These are incoming predictable A sources. They are not the receiving
physical sources. Finite A intensity survives conditioning on the
independent non-A clock, and the physical weights do not jump at known
non-A atoms. TSC/NAC's actual product rule is the appropriate input.

For Phi_p(n,m)=n^p m^(1-p), its derivatives are p r^(p-1) and
-(p-1)r^p. Direct substitution yields

    partial_t E_p|diag=-p H_p/h+p B_in,p/h-(p-1)O_in,p.

In particular the discount coefficient is p/h. There is no factor
p-1 multiplying this term.

## 2. Integrated strip edge and cancellation of the incoming sources

The exact endpoint decomposition in ZTD2 first subtracts
H_p(t-epsilon) and then integrates the terminal derivative at the
fixed left time. Its averaged limit is the physical endpoint boundary
minus that terminal derivative. Consequently its signs are

    boundary +p integral H_p/h-p integral B_in,p/h
             +(p-1) integral O_in,p.

The diagonal full A operator is computed with postweights. Its source
cross terms are

    p(B_tr,p-B_in,p)/h
       -(p-1)(O_tr,p-O_in,p).

Subtracting this operator from the strip entropy edge cancels the
incoming B and O terms exactly. It gives

    integral P_R,p
      = boundary+p integral H_p/h-p integral B_tr,p/h
        +(p-1) integral O_tr,p-integral C_A,p-C_0,p.

This is ZTD7 with all factors and signs checked. Multiplying by h/p
and solving for the spacetime power gives ZTD8, including the favorable
negative whole receiving-source term. The range-current formula
p(p-1) integral r^(p-1)(J_n-r J_m).grad_x log r also has the correct
perspective chain-rule factor.

The physical non-A contribution C_0,p is the sum of exact endpoint
entropy changes, not a linearized generator source. It can be treated
by the fixed-observation SDK interpolation and the summable clock
mass. This does not replace postweight terminal current by physical
current before taking a justified diagonal limit.

## 3. Logarithmic masses and regularization

For n log(n/m), the two perspective derivatives are 1+log r and -r.
The terminal derivative is therefore

    -(H_log+N)/h+(L_in+B_in,log)/h-O_in,log.

The A receiving-minus-incoming recent cross loses its unit terms
because receiving and incoming source masses agree. Subtraction gives

    integral P_R
      = boundary+integral(H_log+N-L_in-B_tr,log)/h
        +integral O_tr,log-integral C_A,log-C_0,log.

Thus ZTD10 retains the correct unit source/death mass difference.
It is not legitimate to cancel two independently infinite negative
source logarithms. The source explicitly avoids that operation: derive
with positive entropy regularization, combine the source differences,
then remove the regularization in the inequalities used by RDG. Literal
unregularized equalities are only asserted when their terms are finite.

## 4. Diagonal and endpoint scope

At fixed positive e,h and entropy regularization, bounded A rates and
the power cap give the terminal-weight bounds needed for the averaged
trace. The terminal derivative is an almost-everywhere/averaged trace;
no continuity of the rough acceptance function is needed. Fixed
deterministic physical endpoints are almost surely not non-A atoms;
one-sided endpoint traces are used otherwise. Finite jump truncations
and the actual SDK/NAC controls are available before their removal.

The audit does not infer an estimate uniform in e for a differentiated
spatial current. Positive regularization, fixed-parameter chronology,
and an exact physical entropy balance are distinct from the required
uniform finite-strip-to-diagonal bound.

## 5. What theta=0 does and does not establish

The same calculation for integral m Phi(r) always reproduces
-h^-1 integral m r Phi'(r), the original discounted death term.
Incoming sources become receiving sources through the postweight A
cross term; their conversion does not diminish that death coefficient.

Theta=0 removes PWH's future Gaussian heat-loss edge. FPB can pay the
additional future-remainder current in the shrinking strip. Neither
operation changes the coefficient p/h in the exact endpoint identity.
The resulting formula is the original physical discounted balance,
with coefficient one on the power after multiplying by h/p.

A strict inequality with coefficient kappa<1, or the independent
current upper estimate requested by RAC/RDG, remains necessary. ZTD
correctly leaves that mathematical obligation open.

## 6. Quantitative future-remainder trace addendum

The final source adds the explicit FPB p=2 argument to predecessor
`c05eda295ced76210174a58825a887bfb37c1ab3`; its source algebra is
unchanged. On the reduced-clock strip, FPB gives

    E sum integral |J_R|^2/(q m)<=C K^2,
    K<=a_max epsilon/h.

Here m is the whole population with old weight at least one. The mass
of m is at most two. Cauchy--Schwarz therefore bounds the total added
current by C K sqrt(S_strip), where S_strip is the non-A clock size.
RAC's bounded velocity log score introduces only C_R. Since
E S_strip<=C epsilon, division by the physical strip width gives
C_R K/sqrt(epsilon)<=C_R sqrt(epsilon)/h, tending to zero for fixed h,
uniformly in e. For power p>1 the entropy test adds a bounded factor
C_p h^(1-p), so the same fixed-h vanishing holds.

This is a valid strengthening of the trace justification. The weaker
O(K) logarithmic energy alone would give a bound of order h^-1/2 after
division by epsilon, not a vanishing error; it must not be substituted
for the p=2 argument. The strengthened trace still returns the same
critical physical discounted balance and no strict contraction.
