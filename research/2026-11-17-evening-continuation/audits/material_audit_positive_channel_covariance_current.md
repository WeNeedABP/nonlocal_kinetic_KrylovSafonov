# Independent audit of CAC28 positive-channel covariance current

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Status: **NO_GAP_FOUND in the stated finite-edge, source and parameter scope.**
The leading signed covariance current remains an explicit unproved obligation.

Audited source: `../notes/product_positive_channel_covariance_current_decomposition.md`,
CAC28 v1, blob `9a0eec6bfb74193c7f775e928a6df3f89bf89950`.
Read completely together with PCE28 v1,
`559287ad7c3006b25da1517bcbae6aab5bd2a8d1`, and EWR28 v2,
`387989a2fc5d9c5fca1d5302bcd87f450345bf3a`.
CSP28 v2 and KPF28 v1 were independently checked in the present run;
their exact formulas are used at the places listed below.

## 1. Actual source and the moving whole-shell mask

The additional lower mask is legitimate with the same fixed dictionary.
For each h, the last omitted lower shell has outer radius at most
2 r_h, up to the stated endpoint convention. Thus the entire newly
omitted part is contained in a ball of radius C r_h, where
r_h=tau^(1/(2-sigma))/kappa_h. EWR's paired second-derivative estimate
applies on this ball and gives

    C kappa_h^2 int_(|w|<=C r_h) |w|^2 nu(dw)
       <=C tau kappa_h^sigma.

There is no first-difference PV subtraction and no inverse delta.
The upper active edge is unchanged, so the true outer residual is
still q-lambda>=0. Its receiving terms are favorable against the
actual monotone CSP gradient; the remaining sender loss is the
one-sided PCE/EWR bound. The active cell cancellation also remains
exact. This proves CAC3 in its displayed LOWER-current scope.

The source vector consists of all predeclared cell means, regardless
of whether a given cell is active at h. Only the mark features are
masked. CAC does not differentiate that mask inside an auxiliary
potential, so it introduces no omitted label derivative.

## 2. Algebra and both finite-edge signs

For one active nonnegative channel, the posterior values obey
0<=A_i,A<=Lambda-lambda. With C=U(A_1-A_0), W=PC, direct expansion
of A=(1-u)A_0+u A_1 gives

    N_0=AP_0-W,    N_1=AP_1+W.

CSP's linear monotone repair cancels from its Euler defect. Writing
r=1+delta gives exactly

    Delta(X)=H(X)-DH(X).X
            =X_0^r+X_1^r-2^(-delta)(X_0+X_1)^r.

Its minimum at equal colors is zero; its maximum on a fixed total
mass is (1-2^(-delta))P^r<=delta log(2) P^r. In particular the
defect is nonnegative, but it must not be set to zero.

For D_H(X,Y)=H(Y)+DH(Y).(X-Y)-H(X), elementary cancellation gives

    [DH(Y)-DH(X)].X =D_H(X,Y)+Delta(X)-Delta(Y).

Insert this identity and its reverse into the symmetric generator
pairing. The result is precisely CAC10, with its factor 1/2 and
with the radial term (A_X-A_Y)(Delta(X)-Delta(Y)). Both Bregman
terms have nonnegative coefficients. No reversal of the concavity
gap is used.

The covariance part is equally exact: beta_1-beta_0=-r Z_delta,
where Z_delta=(P_1^delta-P_0^delta)/delta. Symmetry of the even cell
then gives

    -r int Z_delta L_j W
      =(r/2) int int (Z_delta'-Z_delta)(W'-W).

Its leading delta-to-zero term is the Shannon log-odds/covariance
cross current, not a small radial remainder. CAC retains its sign
as undetermined. A constant baseline has equal coefficients at the
two endpoints, so its radial defect cancels exactly and leaves the
nonnegative sum of the two Bregman gaps in CAC12.

## 3. Fixed-floor legality and the no-rank summation

At fixed positive h_0 and delta, the CSP first variations are globally
bounded on the declared density cone. Each active channel has finite
stable mass; N_i and W are L1 with bounds supplied by their actual
bounded source labels. Thus all finite-channel pairings are ordinary
absolutely integrable pairings. Also Z_delta is bounded at this fixed
floor/exponent. The defect and Bregman formulas can therefore be
expanded and integrated without separate divergent terms.

For the full constant baseline, the paired stable generator of K_h
is L1 at a positive floor. Annular approximations converge in L1,
and the nonnegative Bregman integrals increase to their complete
value. This justifies CAC12 without dropping the small or large marks.

For the radial defect, |A_X-A_Y|<=Lambda-lambda and
|Delta(X)-Delta(Y)|<=Delta(X)+Delta(Y). Translation invariance
therefore proves CAC13. The active cells are DISJOINT and all have
|w|>=r_h. Consequently

    sum_active nu(E_j)<=nu{|w|>=r_h}
                    <=C kappa_h^sigma tau^(-sigma/(2-sigma)).

No number-of-cells factor is present. The same argument for the
actual k-copy axis-supported jump measure adds only the fixed k
block factor, not a kd-dimensional isotropic stable measure.

These identities concern the approximated observed JUMP current.
Any complete kinetic rectangle must still insert its exact transport
commutator, auxiliary-copy current and physical-time faces. CAC does
not claim those terms have already been paid.

## 4. Integrated parameter and fine-face checks

On the normalized original product law,

    int P^(1+delta)<=||P||_infinity^delta
                   <=C_k exp(C_k delta Z).

Since int_(h_0)^1 kappa_h^sigma dh=log(1/h_0), the summed radial
source has exactly the scale in CAC15. With tau=Z^(-s_0), it tends
to zero if

    b_delta>1+s_0 sigma/(2-sigma),
    delta=c Z^(-b_delta).

Taking b_delta at least as large as the safe PEA factor exponent
is allowed. PCE/EWR's weighted source bound has no reciprocal
exponent, so this further decrease of delta leaves that certificate
intact. The bounded-density condition delta log M_den<=C_0 holds
because delta Z tends to zero.

If the squared label/factor radius is O(Z^a), KPF's normalized
coefficient fine face is controlled by Z^(a+b_delta) times the
product Brier risk, with a smaller entropy term. Choosing one fixed
odd k with (k+1)/2>a+b_delta makes it vanish. The rank exponent and
b_delta do not depend on this fixed k; only structural constants do.
This is a consistent order of choices, not a dimension-free bound.

## 5. Audit conclusion

CAC28 correctly removes the nonhomogeneous shared-coefficient radial
error by a literal vanishing source and isolates the exact sum

    sum_j (r/2) int int Delta_w Z_delta Delta_w W_j nu(dw)dy.

Neither its sign nor an auxiliary potential paying it is proved.
The favorable baseline and channel Bregman terms remain available.
The note makes no subtraction of unpolarized PEA upper estimates,
no new-law substitution, and no claim of communication or a solution
of the original Holder target.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
