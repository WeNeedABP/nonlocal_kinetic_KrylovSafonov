# Independent audit: the full even-row Gaussian Brier clock

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to GBC27 version 1.

Reviewed complete source:
`../notes/alternative_full_even_row_gaussian_brier_clock.md`,
Git blob **bc0082d3b62cf82363299596917b2678d0482ca8**.

The exact paired Gaussian lower bound, its positive quadratic, the
copy Fisher cancellation, and the true bounded killing debit are
valid. The resulting clock has a genuine power loss at its fine
edge. The note correctly states that its present exit estimate does
not close the native argument.

## 1. Law and covariance conventions

The operator is the ORIGINAL increment-even row, with zero canonical
velocity drift, not a natural ground transform. In free-transport
coordinates `(X_s-sV_s,V_s)` its jump is exactly L_s w and the
continuous transport cancels. Pairing w and -w is legitimate even
when the actual multiplier retains latent history. It does not
assume receiving symmetry.

The covariance K is the weighted future kinetic covariance from
GSP27. Its factor two is retained: C=2 theta K. Thus

    C_s=-2theta r^a L_sL_s^T,
    L_s^T C^-1 L_s=(a+2)theta^-1 R^-2 Id,
    a=(2-sigma)/sigma, R=r^(1/sigma).

The GSP scalar two-by-two inverse was checked against this scaling.
In particular `R^(2-sigma)=r^a` and `R^-sigma=r^-1`, which are the
powers needed in the two terms of GBC6.

## 2. Exact full-row Gaussian likelihood lower bound

For zeta=L_s^T C^-1(y-z), the Gaussian pair divided by its original
kernel is exactly

    exp(-|C^-1/2 L_sw|^2/2)cosh(zeta.w)-1.

Splitting off the negative term `1-exp(-|h_w|^2/2)` leaves a
nonnegative quantity at EVERY mark. On |w|<=bR, `cosh x-1>=x^2/2`
and the exact leverage give its lower bound. The matrix integral
of ww^T against nu is

    |S^(d-1)|/[d(2-sigma)] (bR)^(2-sigma) Id.

Using q>=lambda on that positive part and q<=Lambda on the negative
part reproduces the stated coefficient c_+. The entire negative
tail is integrable and has size `C theta^(-sigma/2)/r`; no receiving
tail has been dropped. All latent q dependence disappears only
through these allowed pointwise bounds.

At a positive Gaussian floor, the full observed source is absolutely
integrable in output. This follows directly by the second difference
bound in L1 for small marks and the finite large-mark rate. Therefore
the finite-annulus algebra passes to the full source. Its positive
part also has the stated monotone lower-bound interpretation. A
physical phase density is not needed.

## 3. Brier first variation and the exact Fisher sign

For `B=int P_0 P_1/(P_0+P_1)`, differentiating in its two positive
arguments gives the nonnegative coefficients u^2 and (1-u)^2.
Thus multiplying the two physical source inequalities by those
coefficients and integrating gives GBC9 with the same immutable bit.

The Gaussian derivative is one half of C_s contracted with the
output Hessian. Since C_s=-2theta r^a L_sL_s^T, it is the
BACKWARD operator `-theta r^a D_s^2` on each copied density.
The Brier differential for D_s^2 is
`2 int P|D_su|^2`; hence GBC10 has exactly the negative factor
`-2theta r^a`. There is no missing factor two.

The posterior derivative is

    D_su=-E[(I-u)zeta|Y].

Conditional Jensen gives
`|D_su|^2<=E[(I-u)^2|zeta|^2|Y]`. This inequality does not divide
by u(1-u), and remains valid near a pure output. The positive
physical quadratic consequently pays the entire backward-copy
Fisher term when c_+>=2theta.

With the displayed choice
`theta=(lambda c_(d,sigma)/16)b^(2-sigma)` and the exponential
factor at least 1/2, one has c_+>=4theta. The condition on that
exponential is achieved by choosing b small because its exponent
is a fixed structural multiple of b^sigma. The residual quadratic
is nonnegative. This proves the full-law inequality

    partial_s B>=-C_- B/(T-s).

The calculation really uses the retained positive likelihood term;
a lower bound by the negative rate alone would not justify this
copy cancellation.

## 4. Actual killed mass, including atoms and receiving exits

For an actual alive submeasure, the linear equation retains the
full physical source and subtracts its TRUE receiving exit measure.
On the nonatomic part of that measure, the Brier derivative has
loss coefficients u^2 and (1-u)^2 in [0,1]. Its debit is therefore
at most the removed mass.

At a time atom, integrate those derivatives along the segment
from the pre-removal density to the post-removal density. The
same bound holds pointwise along the segment, including limits
where a final color density vanishes. This checks the secant
convention, rather than applying an ordinary chain rule across
an atom. Initial removals and source-then-immediate-removal atoms
are handled in the actual chronology stated in the source.

For a killed velocity jump the full receiver gain and its exit
sink cancel at the linear measure level. Applying a lower bound
to the complete physical part and an upper bound to the sink may
lose useful cancellation, but it remains a valid inequality. No
second physical exit event is being introduced. Positive birth
sources have a nonnegative Brier first variation.

These observations prove GBC14 as a distributional/BV inequality
on every positive observation floor.

## 5. Integrating factor and the remaining parameter obstruction

The derivative of `(T-s)^(-C_-)` is `C_-/(T-s)` times itself.
Thus GBC14 integrates to exactly

    B(s,T)>=((T-s)/(T-s_0))^C_- B(s_0,T)
       -int_(s_0,s] ((T-s)/(T-v))^C_- dK(v).

The sink weights lie between zero and one. The integral is bounded
by total killed mass, but that mass need not be smaller than the
positive power term. The source keeps this distinction.

The relevant GGF27 v2 source was read in full. With
`L=log(1/alpha)`, `delta_alpha=alpha log L` and `R_f=L^-K`, its
fine alive Brier is O(alpha) while the gray mass estimate is only
O(1/log L). GBC's positive fine face is a fixed power of R_f,
hence a fixed negative power of L. The latter is asymptotically
smaller than the available gray-mass bound. The claimed failure
of that particular estimate to close is therefore correct; it
is not a claimed counterexample to a sharper joint killed current.

The exact stopped-endpoint own-color fidelity from GGF is retained
as a possible additional input. GBC does not price an exit-weighted
posterior by that fidelity without a further argument.

## 6. Reviewed source versions and scope

The covariance calculation uses GSP27 v2
`094d26f47151a5b4b26024487a78dfb04cc01000`; its Taylor remainder
theorem is not used in this audit of GBC. The exit and fine-face
comparison uses GGF27 v2
`1586efce4a48fbcfa1844ca5ee67918e88cb2065`. The Gaussian posterior
identity was reconstructed directly above, so no additional
coefficient-potential claim from BGR is needed for the core clock.

The result is a full-original-row Gaussian Brier current inequality
with all true exits and a quantified fine-edge power cost. It does
not apply unchanged to the nonsymmetric natural row, does not
assert unblurred occupation density, and does not resolve the
unrestricted Holder problem.
