# Whole-file audit of the all-small-clock relative-entropy bridge

Date: 2026-10-26. Auditor: `/root/fresh_target_attack/parabolic_fiber/ehs_fresh_audit`.

**Verdict: NO_GAP_FOUND for the stated actual expected noise occupation.**
The Palm marginal identity, component entropy formula, all-clock
integrability, explicit C_Q, conditional mixture estimate, and finite-base
entropy chain rule are correct. The result compares two entropies without
bounding either one dynamically. It supplies no spatial uniform-integrability
estimate by itself.

I read the complete frozen source
`noise_occupation_relative_entropy_bridge_20261026.md` and verified its
Git blob hash as `8f3ad0b44efb4ac5325c918b61c575d9f9b8492c`.
I also read the following complete inputs and verified the exact hashes
listed in the source:

- GCL: `9e69ce2157cc3677fbb8d8bc6279f5c324a11623`;
- NIO: `0463684605013f478169c7e77ce8ca2997d985d6`;
- NGE: `d930cca9111275abd19c4a2246816a9e77b59b35`.

This review is not a blind fresh-context audit. The construction belongs
to the same research thread as NGE, EHS, and ECT. I previously reviewed
EHS and ECT, and before this NRE file was assembled I checked the proposed
component Gaussian entropy calculation and requested a finite physical
reference region for the chain rule. NGE is an explicitly supplied input
read here; I do not claim to have originated its observation or conducted
its earlier review. The present audit independently reconstructs every
display in the complete NRE1--4 source. GCL's existing lift and marking
construction are inputs, not newly proved existence results.

## 1. Actual Palm measure and the exact projection

The source correctly starts from the existing actual process with its
GCL mark representation. At each predictable prestate, the marked
compensator is dr nu(dq), with the current Brownian path conditionally
standard. GCL's odd increasing tail map remains odd after heat smoothing,
and its derivative remains between ell and L. Thus all of NRE1.1,
including the zero value at the origin and the oddness used in NRE2,
follows from the stated input.

For a nonnegative physical age-position test phi, the whole inserted
interval contributes exactly q phi(r,X_r), independently of its
interpolated velocity. Position is continuous, so X_r is the predictable
pre-jump position. The stopped indicator 1_(r<=tau) is predictable and
retains the triggering event. Compensation therefore gives

    N_Q(phi(r,x))
      = E integral_0^T 1_(r<=tau) phi(r,X_r)dr
                                      integral_0^Q q nu(dq)
      = J_Q mu(phi).

Changing <=tau to <tau in the Lebesgue-time integral changes nothing.
The current mark is not conditioned on survival after its event. This
is precisely why the clock weighting and conditional Brownian law remain
the unmodified ones at an exit-triggering event.

Direct integration gives

    J_Q=c_alpha integral_0^Q q^(-alpha)dq
       =c_alpha Q^(1-alpha)/(1-alpha).

It is positive and finite for finite Q>0 and 0<alpha<1. In particular
N_Q(1)=J_Q E tau<=J_Q T. Infinite activity at q=0 causes no problem:
one can first restrict q to [epsilon,Q] and then use monotone convergence
for this nonnegative occupation measure. This is an expected Palm
identity, with no pathwise identification of noise time and physical time.

## 2. Component relative entropy on the whole velocity line

Fix an admitted history, q, and 0<s<q. The map H=H_(q,s) is a smooth
increasing bijection with ell<=H'<=L, and Y=v+H(B_s). Its density is

    j(y)=phi_s(H^(-1)(y-v))/H'(H^(-1)(y-v)).

Changing variables y=v+H(b) in minus the integral of j log j yields

    h(j)=h(N(0,s))+E log H'(B_s)
        =(1/2)log(2pi e s)+E log H'(B_s).

The bounded logarithmic Jacobian and Gaussian second moment make these
ordinary finite integrals for each s>0. The standard Gaussian reference
has minus log density equal to y^2/2+(1/2)log(2pi). Consequently

    D(j||gamma)
       =(1/2)E Y^2-1/2-(1/2)log s-E log H'(B_s).

There is no omitted Jacobian, mean term, or normalization constant.
Oddness gives E H(B_s)=0, while H(0)=0 and |H'|<=L give
E H(B_s)^2<=L^2s. Therefore E Y^2<=R_0^2+L^2s, and the lower derivative
bound gives exactly NRE2.1. Its right side is at most a fixed multiple
of 1+|log s| on 0<s<=Q.

The formula uses the full observed velocity line. No truncation of Y,
no lower clock cutoff, and no lower bound on the internal age s are
hidden in it. The endpoints s=0 and s=q have zero ds measure; all
conditional changes of variables used by the proof are at 0<s<q.

## 3. Clock integration and the explicit constant

For q<=1,

    integral_0^q |log s|ds=q(1-log q).

For q>=1 it equals q log q-q+2, which is at most q(1+log q).
Thus the source's bound by q(1+|log q|) is valid for every q>0.
Its integral against nu is finite near zero precisely because
q nu(dq)=c_alpha q^(-alpha)dq and alpha<1. The upper endpoint Q is
finite. This verifies NRE2.2 over the entire internal interval.

The normalized joint clock/internal-age measure is

    J_Q^(-1) 1_(0<s<q<=Q) nu(dq)ds.

Its total mass is one. Its first internal-age moment is

    (1/J_Q) integral_0^Q nu(dq) integral_0^q s ds
       =Q(1-alpha)/[2(2-alpha)].

Using integral_0^q log s ds=q(log q-1), its logarithmic moment is

    (1/J_Q) integral_0^Q nu(dq) integral_0^q log s ds
       =log Q-1/(1-alpha)-1.

Substitution into the component upper bound gives

    R_0^2/2+L^2 Q(1-alpha)/[4(2-alpha)]
           -(1/2)log Q+1/[2(1-alpha)]-log ell,

exactly C_Q in NRE2.4. The -1/2 in the component formula cancels the
+1/2 coming from its averaged logarithmic term. The clock normalization
c_alpha cancels as it should.

Although some summands in this expression can be negative, the full
constant is nonnegative: it is the average of valid upper bounds for
nonnegative component relative entropies. Thus it is a legitimate
upper bound without an additional positive-part convention. It remains
finite for every fixed alpha in (0,1), ell,L,R_0, and finite Q>0; no
uniformity as alpha increases to one or Q changes without control is
claimed.

## 4. Conditioning on the physical age-position marginal

After compensation, the prehistory distribution at (r,x) can be
disintegrated against mu. The current clock mark has the independent
predictable intensity nu(dq), and the full interval supplies ds.
Consequently the conditional velocity probability pi_(r,x) is exactly
a mixture over that conditional prehistory distribution and the
normalized joint clock measure above. Selection on post-event survival
would invalidate this simple product weighting, but the source does
not make that selection.

Relative entropy is convex in the probability density. Equivalently,
retain the mixing variables in a joint probability measure, compute
its conditional relative entropy against gamma, and then discard those
variables. Either argument gives

    0<=D(pi_(r,x)||gamma)
       <=(1/J_Q) integral_0^Q nu(dq) integral_0^q
                  E[D(j_(H,q,s)||gamma) | r,x]ds
       <=C_Q

for mu-almost every (r,x). All averaged quantities on the right are
integrable by the preceding calculation. In particular pi has a
density relative to gamma, and hence to Lebesgue measure, even when
the physical age-position marginal is singular.

The component upper density bound can diverge at s=0, so its uniform
boundedness is not used. Entropy control here is weaker and survives
the logarithmic singularity. This verifies the distinction from NGE's
fixed-annulus middle-interval pointwise density comparison.

## 5. Entropy chain rule, including infinite entropies

The finite physical reference region U is sufficient to resolve the
extended-value issue. Both lambda_U and lambda_U tensor gamma have
finite mass. For a density f, the negative part of f log f is bounded
by 1/e, so the negative entropy part is integrable against either
reference. There can be no undefined subtraction of two infinite
negative parts.

If mu has density m relative to lambda_U and pi has density r_(r,x)
relative to gamma, then Nbar_Q has joint density m r. Splitting
log(m r)=log m+log r and integrating gives

    Ent_(lambda_U tensor gamma)(Nbar_Q)
      =Ent_(lambda_U)(mu)+integral_U D(pi_(r,x)||gamma)mu(dr,dx).

The second term is nonnegative and at most C_Q mu(U)<=C_Q T. Hence
the identity is valid with ordinary finite values whenever the marginal
entropy is finite, and with value +infinity on both entropy terms when
the absolutely continuous marginal has infinite entropy. Truncation
or the standard extended chain-rule argument gives the same conclusion.

If mu is not absolutely continuous, joint absolute continuity of
Nbar_Q would imply absolute continuity of its projection, a contradiction.
Thus both entropies are +infinity by the stated convention. The
conditional entropy integral is still finite, so the displayed extended
identity remains meaningful. If mu(U)=0, both measures vanish and all
terms are zero.

This proves both inequalities in NRE3.2 with the exact coefficient C_Q.
For a family with the stated parameters and T fixed, upper bounds on
the two entropies are equivalent, since their difference lies between
zero and C_Q T. The source makes no inference that either upper bound
already holds. It also does not identify this noise occupation with the
full physical phase-space occupation.

## 6. Limits and the remaining dynamical obligation

The proof handles q decreasing to zero and s decreasing to zero by
nonnegative Palm integration together with the finite averaged
1+|log s| bound. The conditional mixture can be constructed directly
over the finite normalized measure J_Q^(-1)nu(dq)ds. No unsupported
continuity of entropy under removal of a cutoff is needed. The uniform
ell,L and bounded prevelocity hypotheses allow the same estimates for
each admitted actual approximation; no limiting rough-process existence
or density result is asserted.

Finally, the clock weighting in this calculation is q nu(dq), whereas
a per-event entropy increment is compensated with nu(dq). Since
integral_0^Q nu(dq)=infinity, an integrable internal-occupation entropy
cost does not supply an integrable fixed charge per event. A dynamical
identity could have additional cancellation or small-q factors, but
none is proved by this comparison. NRE4 states that limitation correctly.

No substantive repair is required. I changed only this audit file and
made no source edits or commit.

## Complete revised-version review: NRE1--5

I reread the ENTIRE revised source, including all of NRE1--5, and
verified its Git blob hash as
`782e51dba195d6c51f2967ebd54f087d2804187f`. Removing only the appended
NRE5 section reproduces the complete earlier blob
`8f3ad0b44efb4ac5325c918b61c575d9f9b8492c`; NRE1--4 are byte-identical.
The final combined verdict is **NO_GAP_FOUND for the complete revised
source**, with the same actual-lift, finite-reference-region, and
non-dynamical scope described above.

This revised-version review also has shared component-check provenance:
before NRE5 was appended, I checked the proposed fixed-q derivative
identity and communicated its endpoint limits to the author. The present
review checks the complete assembled source and its interfaces, rather
than treating that prior component check as approval of the whole file.

### Fixed-interval martingales and the exact derivative

Hold the physical prestate, its frozen odd bi-Lipschitz T, and q fixed.
For 0<s<q,

    M_s=P_(q-s)T(B_s)=E[T(B_q) | F_s^B],
    A_s=P_(q-s)T'(B_s)=E[T'(B_q) | F_s^B].

The derivative T' is the almost-everywhere bounded derivative. The
Gaussian B_q avoids its exceptional Lebesgue-null set. The two displayed
conditional expectations are legitimate: T(B_q) is square-integrable
by Lipschitz growth, and ell<=T'<=L almost everywhere. In particular A
is a positive bounded martingale, while oddness gives M_0=0.

On compact subintervals of (0,q), heat smoothing and Ito give

    dM_s=A_s dB_s,
    dA_s=H_(q,s)''(B_s)dB_s,
    E M_s^2=integral_0^s E A_u^2 du.

The backward heat drifts cancel in both differentials. The same density
change of variables used earlier, now against the Gaussian with variance
L^2s, gives

    D_s=log L-E log A_s+E M_s^2/(2L^2s)-1/2.

It is nonnegative by relative-entropy positivity. Since E log A_s>=log
ell and E M_s^2<=L^2s, it is at most log(L/ell). This proves both parts
of NRE5.1, including the scale-dependent normalization.

Ito applied to log A gives

    -(d/ds)E log A_s
       =(1/2)E[(H_(q,s)''(B_s)/A_s)^2].

Differentiating the remaining variance quotient gives

    [E A_s^2-s^(-1)integral_0^s E A_u^2du]/(2L^2s).

These are precisely the two terms in NRE5.2. The second is nonnegative
because the second moment of the square-integrable martingale A is
nondecreasing. Both terms are finite on compact internal-age intervals,
where the heat derivatives and inverse of A are uniformly bounded.
There is no missing negative term from the changing reference variance.

### Endpoint identities and integrated production

At s=0, A_s tends to the deterministic
a_0=P_q T'(0). The martingale variance formula then gives
E M_s^2/s -> a_0^2. Thus

    D_0=log(L/a_0)+a_0^2/(2L^2)-1/2.

It is nonnegative, either by taking the limit of D_s or by identifying
it as the relative entropy between centered Gaussians of variance
a_0^2 and L^2.

At s=q, bounded martingale convergence gives A_s->T'(B_q) almost surely
and in L2. The positive lower bound ell permits dominated convergence
of log A_s. Also M_s->T(B_q) in L2. The change-of-variables formula for
the bi-Lipschitz terminal map therefore shows that the limit D_q is
exactly D(Law(T(B_q)) || N(0,L^2q)), not merely an abstract monotone
limit. It is finite even when T' exists only almost everywhere.

Integrating the smooth identity first on [epsilon,q-epsilon] and then
using the two endpoint limits gives

    integral_0^q D_s' ds=D_q-D_0<=log(L/ell).

The nonnegative rate justifies the improper integral by monotone
convergence. No unproved integrability of individual endpoint heat
derivatives is required. This verifies NRE5.3 completely.

### Compatibility with Palm averaging and the earlier entropy bridge

For each actual event, D_s is a conditional entropy already averaged
over its Brownian interpolation, conditional on the predictable frozen
prestate and q. The uniform bounds yield

    integral_0^q D_s ds<=q log(L/ell),
    q integral_0^q D_s' ds<=q log(L/ell).

Compensation with the same predictable pre-exit convention as NRE1
therefore gives both NRE5.4 bounds, with
J_Q mu(total)=J_Q E tau. They remain valid for the triggering event's
complete internal interval. All quantities being integrated here are
nonnegative, so the passage to arbitrarily small q is valid by Tonelli.

The extra q in the second bound is substantive. Without it, the
per-event bound log(L/ell) is integrated against the infinite measure
nu((0,Q]), and no finite rate budget follows. The first bound already
contains that size factor through its internal-age occupation integral.

Translation by the physical prevelocity v shifts both probability laws
and preserves D_s. Its natural reference then becomes N(v,L^2s), which
depends on the component and internal age. This is different from the
single fixed standard Gaussian reference in NRE2--3. Consequently NRE5
does not replace the fixed-reference mixture calculation or give a new
physical-time derivative of the spatial entropy. The finite-U chain
rule and its singular/+infinity conventions remain exactly as reviewed
above.

For T_H(z)=c(H)z, A_s=c(H) and

    D_s=log(L/c(H))+c(H)^2/(2L^2)-1/2

is constant in s. Both production terms vanish. Different hidden
prestates can still have different coefficients and colors, so zero
component production does not eliminate the mixed coefficient/color
covariance. The final warning about FCE's Hessian pairing is therefore
correct. The complete revised source supplies a positive internal
component-production identity and finite size-weighted Palm bounds,
while leaving the earlier bare-event dynamical obligation unpaid.

No repair is required for the revised file. I appended only this
complete-version review and made no source edit or commit.
