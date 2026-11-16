# Binary information does not pay the full smoothing-posterior pair

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **BIP26**, version 2.
Status: written exact posterior calibration; independent audit requested.
Scope: one output pair of a genuine stable kinetic smoothing channel,
a compact atomic prior, and smooth scalar original-even rows at one
fixed ellipticity tuple. This is a snapshot obstruction, not an
integrated-current counterexample, a native family, or a target solution.

## 1. The proposed shortcut and exact pair quantities

FHB, independently reconstructed by UPI26, controls arbitrary coefficient increments through the square root
of the COMPLETE smoothing posterior. Its information bill is joint
kernel dissipation minus output density dissipation. A tempting
native shortcut is to replace that complete posterior information
by the information of the immutable binary color, perhaps by
subtracting entropy estimates for the two colors.

The following pointwise comparison is false, for every lambda<Lambda:

    J_q >= -C B_color,                              (BIP1)

uniformly in the original scalar row, compactly supported prior and
its binary label, even with the smoother and the two output points
fixed. Here C is allowed to depend on the fixed parameters and on
that compact prior-support bound, but not on the coefficient's
individual derivatives or the changing atomic prior.

To specify the quantities, let j_k,j_k'>0 be the unnormalized joint
smoothing densities of four original prior atoms at two output
points. Atoms 1,2 have color zero and atoms 3,4 color one. Put

    P_i=sum_(k of color i) j_k,     P_i'=sum_(k of color i) j_k',
    rho=P_0+P_1,                  rho'=P_0'+P_1',
    p_i=P_i/rho,                  p_i'=P_i'/rho',
    m_i=sum_(k of color i) q_k j_k,
    m_i'=sum_(k of color i) q_k j_k'.

The unweighted binary pair information and the coefficient-weighted
pair current are

    B_color=rho' KL(p'||p)+rho KL(p||p')
           =sum_i (P_i'-P_i)log(p_i'/p_i),

    J_q=sum_i (m_i'-m_i)log(p_i'/p_i).              (BIP2)

The displayed identity for B_color uses sum_i p_i=sum_i p_i'=1.
These are the pair terms obtained by subtracting the uncolored
convex entropy pairing from the sum of its colored pairings.
The sign convention in BIP2 is fixed; no sign is inferred from
the name of a physical forward or backward ledger.

## 2. Four atoms give a first-order adverse current

Fix a in (0,1/16) and 0<epsilon<a. First give the algebra with
a common positive scale c:

    (j_1,j_2,j_3,j_4)=c(1/4,1/4,1/4,1/4),

    (j_1',j_2',j_3',j_4')
       =c(1/4+a+epsilon/2,
           1/4-a+epsilon/2,
           1/4-a-epsilon/2,
           1/4+a-epsilon/2),

    (q_1,q_2,q_3,q_4)=(lambda,Lambda,lambda,Lambda). (BIP3)

All entries are positive, rho=rho'=c, and

    p=(1/2,1/2),       p'=(1/2+epsilon,1/2-epsilon).

Write R=Lambda-lambda>0 and

    L_epsilon=log[(1+2epsilon)/(1-2epsilon)]>0.

Direct summation gives

    m_0'-m_0=c[-R a+(lambda+Lambda)epsilon/2],
    m_1'-m_1=-(m_0'-m_0),

    B_color=c epsilon L_epsilon,
    J_q=c[-R a+(lambda+Lambda)epsilon/2]L_epsilon.  (BIP4)

Therefore

    J_q/B_color= -R a/epsilon+(lambda+Lambda)/2
                                               ->-infinity. (BIP5)

The adverse current is first order in epsilon, while binary pair
information is second order. Thus no constant in BIP1 is possible
at this one fixed positive contrast.

This is not caused by infinite logarithms or rare zero posterior
components: all four joint entries stay bounded above and below
by fixed positive multiples of c, and both color posteriors stay
in a fixed compact subset of the open simplex.

## 3. Realization by the actual positive kinetic stable smoother

The four vectors are genuine smoothing posteriors, not arbitrary
incompatible conditional probabilities.

Fix any h>0 and UPI's positive continuous integrable density K_h
on R^(2d). Fix two output points z,z'=z+D_0w_0 with w_0 nonzero.
Define the continuous positive likelihood ratio

    R_y=K_h(z'-y)/K_h(z-y).                        (BIP6)

It takes a value below one and a value above one. Otherwise
translation invariance of the integral of K_h would force
K_h(z'-y)=K_h(z-y) everywhere. A nonzero continuous positive
integrable density cannot be periodic under a nonzero translation:
a small positive-mass ball and its sufficiently separated repeated
translates would have infinite total mass.

Choose y_minus,y_plus with R_(y_minus)<1<R_(y_plus), and let Gamma
be the compact line segment joining them. By continuity the image
of Gamma contains an open interval about one. Choose a>0 small
enough that the interval [1-6a,1+6a] lies in that image. This
choice is fixed before epsilon decreases.

For every epsilon in (0,a), the four desired likelihood ratios are

    r_1=1+4a+2epsilon,   r_2=1-4a+2epsilon,
    r_3=1-4a-2epsilon,   r_4=1+4a-2epsilon.         (BIP7)

By the intermediate value theorem choose y_k in Gamma with
R_(y_k)=r_k. The four ratios are distinct, so the selected points
are distinct. Define the original atomic probability weights by

    mu_k=c_epsilon/[4 K_h(z-y_k)],
    c_epsilon=
       [sum_(k=1)^4 1/(4 K_h(z-y_k))]^(-1).        (BIP8)

They are positive and sum to one. Their joint output densities are

    mu_k K_h(z-y_k)=c_epsilon/4,
    mu_k K_h(z'-y_k)=c_epsilon r_k/4,

which are exactly BIP3 with c=c_epsilon.

Since K_h is positive continuous on the fixed compact z-Gamma,
c_epsilon has fixed positive lower and finite upper bounds. The
entire family of original priors has one fixed compact support
bound, hence uniform moments of every positive order. Only four
atoms are used.

For each epsilon choose a smooth scalar function a_epsilon(y) in
[lambda,Lambda] equal to lambda at y_1,y_3 and to Lambda at y_2,y_4.
For example use two disjoint smooth bumps at the latter points
avoiding the former two, with amplitudes at most one. Then

    q_epsilon(t,y,w)=a_epsilon(y)                  (BIP9)

is a smooth bounded original-even row, independent of w and t,
realizing all four q_k. Its individual derivatives need not be
uniform; no such premise is permitted in BIP1. This is a scalar
coefficient representation with a fixed bounded factorization
budget, rather than an increasing-rank example.

Thus the failure is realized with the genuine K_h posterior and
admissible smooth scalar coefficients at the initial snapshot of
the chosen atomic prior. No assertion that these data satisfy the
native later-source and small-work hypotheses is made.

## 4. The information retained by UPI is genuinely larger

Because rho=rho', the complete joint-posterior pair information is

    I_full=sum_k (j_k'-j_k)log(j_k'/j_k).

As epsilon tends to zero, the normalized value satisfies

    I_full/c_epsilon ->
           2a log[(1+4a)/(1-4a)]>0,               (BIP10)

whereas B_color/c_epsilon tends to zero quadratically. The
within-color part of the complete information therefore remains
positive. It is exactly that latent within-color rearrangement
which the scalar q values exploit to create BIP4's adverse term.

The information chain rule is consistent with this. Subtracting
the binary pair information from I_full leaves the sum of the
within-color joint-minus-colored-output information terms, all
nonnegative. One cannot subtract LOWER bounds for two physical
entropy productions and thereby discard those terms: the direction
of the needed comparison has not been supplied.

The complete posterior bill in UPI can pay this snapshot. BIP26
only shows why the small binary bill cannot replace it uniformly.
It does not contradict the UPI theorem, the bounded-factorization
occupation theorem, or any independently proved scalar-row Holder
result.

## 5. What survives for the native investigation

A useful native estimate may still exploit the actual dynamics,
the original immutable label, receiving curvature and the common
reward field to control the within-color rearrangement appearing
here. This calibration does not include those premises.

The next genuine obligation is therefore not a scalar data-processing
identity alone. It is a dynamic estimate showing that the adversarial
within-color coefficient/current correlation is paid by the native
full-mark work or cancels after the exact physical-time/source
integration. An isolated posterior-pair comparison of the form
BIP1 cannot supply that missing step.

## Exact sources and review boundary

- FHB, research/2026-11-04-window/regularization_full_latent_entropy_deficit.md,
  blob d8ca15327aefd82c61e24dd55f8010a4d5d8e2a0, read completely.
  FHB6 already identifies the entire-source information bill and the
  unpaid within-label/cross-current terms. The obstruction mechanism
  is inherited; BIP26 is an explicit four-atom Shannon pair calibration.
- MC, research/2026-10-28-window/mixed_current_covariance_obstruction.md,
  blob 60e2101cf768cba55aeea9f6ce9b2b5ce5020006, read completely.
  It already gives an exact coefficient-color covariance formula and
  an actual short-time example with positive Brier current despite
  zero live jump energy. BIP26 does not strengthen its actual-law
  scope. Its different endpoint is the divergence of J_q/B_color for
  every fixed positive contrast with a fixed genuine smoother.
- DJC, research/2026-10-29-window/binary_full_diagonal_posterior_cross.md,
  blob bde5624368089bbfe6ccb7cc8af8fc031482a42b, read completely.
  It pays the original live-field crossvariation and explicitly leaves
  the coefficient revelation current. BIP26 does not pay that current.
- LNC, research/2026-11-09-signed-current/notes/local_native_corrections_and_posterior_orthogonality.md,
  blob 3b193c7256d7489d7e9aa02458498aaf352bec56, read completely.
  Its binary-universal local-correction classification has a different
  conclusion and is consistent with this pair calibration.
- UPI26 v1, notes/fourier_universal_posterior_information_and_entropy_deficit.md,
  blob 6b63ce925e412a51594d1128dcd300a26730ec72, especially
  UPI10--14 and UPI23.
- Its independent audit,
  audits/native_audit_universal_posterior_entropy_deficit.md,
  blob f9146997b0d61ee2f5b8f19da4e68c7e36918fcf.
- DCA, research/2026-11-09-signed-current/notes/deterministic_first_source_ages_and_paid_copy_faces.md,
  read for the distinct actual same-prior native current and source
  chronology. No DCA current estimate is inferred from this snapshot.
- BPC, research/2026-11-09-signed-current/notes/degree_one_binary_power_current_and_physical_baseline.md,
  read for the distinction between immutable-bit and live-field
  information payments.

All calculations above are exact. No numerical probe or external
regularity theorem is used. This new note awaits a separate review.

Version 1, blob 523caa0d092d08273782047fb38b66957831f53c, is preserved
at ../versions/native_binary_information_does_not_pay_the_full_posterior_pair_v1.md.
Version 2 adds the inherited provenance and scope reconciliation;
the pair construction and all formulas are unchanged.
