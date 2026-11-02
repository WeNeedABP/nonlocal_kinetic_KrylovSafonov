# Independent audit of the spatial flux balance and polynomial spatial trace

Date: 2 November 2026. Auditor: `/root/trace_geometry`.
Verdict: **NO_GAP_FOUND in both stated auxiliary theorems.**

Sources read completely and independently reconstructed:

- SFT, `copy_spatial_flux_refitting_and_true_faces.md`, final blob
  `7d7a4973148fe61a89157ea6101c4cb293aac211`.
- PST, `copy_original_profile_spatial_trace_poisson.md`, final blob
  `3bbea01809952f61915f6758eaa86d7ff5164f93`, including the stronger
  capped-source uniform trace in PST5 and the subsequent provenance
  clarification. The mathematical PST1--5 audited at `b306f20...`
  are unchanged in this final version.

For SFT I requested the explicit strict-crossing velocity-exit convention;
the author applied it without changing any estimate. For PST I reconstructed
the Poisson entropy optimization, row-canceling source, and spatial classifier
from the communicated idea before reading the completed note.

## SFT: actual exits and the paid covariance

The exit tau_R=inf{t:|V_t|>R} is an actual stopping rule of the unchanged law.
Before it, |V|<=R; the source uses the actual continuous spatial death value.
The strict-crossing convention makes joint measurability in R and the
polynomial-horizon radius a direct rational-time argument for cadlag paths.
It avoids identifying a left-limit boundary touch with an actual crossing.
The weak critical stable maximal tail pays the removed mass by C T R^-sigma.
No velocity overshoot, actual future or exit label is replaced by a cemetery.

The killed spatial continuity equations follow pathwise by differentiating
the transported test and subtracting its actual death value. Their fluxes
are finite because only surviving velocities enter. The survivor conditional
mean minimizes squared label error there; comparing to the full spatial
posterior proves r_R<=r_X. The covariance calculation uses
c_R=E[(I-m_R)V|X,alive], hence |c_R|<=2R m_R(1-m_R).
EBR therefore gives the claimed total covariance-flux norm C R sqrt(L).
This works for sigma<=1 without assuming a first untruncated velocity moment.

## SFT: convolved perspective chain rule and all source atoms

For the surviving positive convolution, q/p lies in [0,1], its gradient is
O(1/r), and the time derivatives of p,q are finite L1-valued measures.
The transport part is time-absolutely-continuous. The derivatives of q^2/p
on the cone 0<=q<=p are bounded, allowing regularization at small p.

Integration by parts gives the sign
2 integral grad b dot(J1-bJ). Its exact decomposition separates the original
covariance convolution from p times the coarse covariance of m_R and u_R.
These are different terms, and the latter is not paid by the former.

At a source atom, the removal segment (p_--theta a,q_--theta s) remains in
the cone because the removed measure is an actual subpopulation. Integrating
-2b_theta s+b_theta^2 a along that segment is exactly the finite perspective
difference. This includes the jump remainder and covers the terminal death
atom. The nonatomic formula also includes a possible singular continuous
source. The coefficient has absolute value at most a, so total exit error
is bounded by delta_R. The same calculation compares the full and killed
observations at the real time faces.

The result is SFT4.2 with error C[R sqrt(L)/r+R^-sigma]. Optimizing the
actual radius gives the displayed exponent sigma/(sigma+1). No conditioning
on an invented postexit phase or ordinary posterior trace is needed.

## SFT: copy debit, four J faces and diagonal

The reflected additive copy has spatial characteristic exponent proportional
to h^(1+sigma)|xi|^sigma/(1+sigma); differentiation gives the spatial stable
generator A h^sigma L_x. Its perspective identity has the dissipative sign
partial_h E_X=-A h^sigma D_X. The cited additive-copy score is only being
used for that fixed independent copy, not the arbitrary original row.

Since the joint copy's spatial coordinate is the same observation, the
tower identity gives J=E_Z-E_X>=0. The immutable-label directed balance is
(partial_t-partial_h)E_Z=T_(k-A)^I. Integration over the rectangle gives
exactly the two physical-time J edges and the two copied-horizon J edges
in SFT6.3, with signs as stated. Nonnegativity of J alone cannot remove
this signed four-face combination.

For R_alpha(h)=h^(1/sigma)alpha^(-1/[2(sigma+1)]), both terms in the SFT
error are C alpha^(sigma/[2(sigma+1)])/h. The condition
p<sigma/[2(sigma+1)] makes its minimum radius on h>=alpha^p diverge,
and the integrated logarithmic error vanishes. Each radius still tests
the same law. SFT's warning that an individual zero-noise limit does not
give a family-uniform polynomial trace is correct.

## PST: the actual source has stronger moments than its reverse clock

For weights in [0,1], the chord bound
exp(theta omega)-1<=(exp(theta)-1)omega gives the all-positive-parameter
Poisson moment bound for the actual weighted event sum. Its second moment
is at most B+B^2 by the jump square formula and deterministic intensity
bound. Infinite weighted activity is legitimate by annular exhaustion and
the finite weighted compensator. A corresponding all-parameter bound is
not asserted for the reflected reverse compensator.

The optional postvalue identity follows from the product formula with the
predictable left value of the accumulated signed clock. Square integrability
of both terminal quantities and maximal inequalities justify localization.
For binary I the equality |M_T-I|=|clip M_T-I|+dist(M_T,[0,1]) is exact.
The bounded terminal error divided by its mean has entropy at most log(1/d).
The exponential variational bound is therefore valid at every theta>0.

Choosing theta=(1/2)log(e+log(e/alpha)) gives the improved trace
C alpha log(e/alpha)/log(e+log(e/alpha)), with the explicit overshoot term.
The inequality d log(1/d)<=C alpha log(e/alpha) is valid when d<=C alpha
and alpha is sufficiently small. The overshoot norm is O(alpha), as follows
also directly from MRP's global range bound and its spare stable moment.
No clipping martingale is used.

## PST: exact receiving average and the spatial classifier

The sampling weight divides by the FULL physical jump density. On pre- and
postvelocities in B_R the lower row makes it at most one. Its weighted
intensity is exactly c_R|B_R|1_(|V_pre|<=R), of order R^-sigma. It may be
noneven because it samples sources and does not define a replacement row.

The postjump profile is a predictable marked test when written as
U(t,X_pre,V_pre+w). Forward compensation therefore gives the exact receiving
average in PST2.4. Binary absolute error is linear in the clipped profile,
which is essential for equality with |q_R-I|. Dividing the source trace by
the sampling intensity yields R^sigma times the logarithmic term and
R^(sigma/2)+1 times the overshoot. The receiving average inherits the sharp
spatial modulus with the SAME exp(C0 alpha) prefactor for every R.

The classifier's near-zero and near-one sets have the displayed Euclidean
separation. Conditional-mean optimality bounds the observed spatial risk
by its classification error. The velocity tail is added as its own event,
not divided by the small threshold. Compact-ball minimization gives joint
Borel distance functions for the continuously varying profile level sets;
empty-set cases are handled by a fixed constant classifier.

At h=alpha^p and threshold alpha log(1/h)/(16sigma), the spatial stable-noise
moment yields the claimed exponent 3kappa(1+sigma)/(4sigma). Taking
R^sigma proportional to sqrt(log(e+log(e/alpha))) balances the source error
and the weak critical velocity tail. The remaining overshoot term is
smaller. This proves a uniform vanishing time-integrated spatial risk.

Finally 0<=J<=E I-E_X=R_X is an exact bounded-posterior inequality. Thus
PST pays SFT's lower copied-horizon J face at every polynomial h=alpha^p,
including the range needed by SFT's exit-radius diagonal. It does not pay
the other three J faces or sign the coarse transport/copy combination.
Those exact remaining obligations are preserved by both sources.

## PST5: the capped source gives the stronger uniform logarithmic trace

I independently reconstructed the improvement after receiving its exact
sampling idea. The original weighted clock has jumps at most one and mean
at most C R^-sigma. Multiplying its increments by the predictable flag
1_(A_-<1) makes the total sampled clock at most two, including the possible
overshooting final jump. This changes only source sampling. The optional
postvalue identity therefore pays its entire original-profile trace by
2E|M_T-I|=O(alpha), including the genuine unbounded-profile overshoot.

The flag is known BEFORE the current mark. It consequently factors out
of the exact kernel cancellation and the uniform receiving-velocity
average. The resulting good-set receiving error is C alpha R^sigma.
The excluded cap flag has time-integrated probability at most
T P(A_T>=1)<=T E A_T<=C R^-sigma. Both that event and the ordinary velocity
tail are removed BEFORE the near-binary Markov estimate, so neither is
incorrectly divided by the small threshold.

With h=exp(-S) and threshold alpha S/(16sigma), the sharp spatial modulus
and the stable spatial-noise moment give the same exponentially small
noise term as before. The total risk is bounded by
C[R^sigma/S+R^-sigma+exp(-cS)]. Choosing R^sigma=sqrt(S) proves the uniform
C S^-1/2 bound on S0<=S<=sigma/alpha. The upper restriction makes the
near-binary separation estimate valid. Beyond that interval, monotonicity
of the SPATIAL stable observation channel gives C sqrt(alpha), with no
monotonicity claim about the original physical evolution.

Thus the stronger all-S bound and the polynomial-horizon J trace follow
exactly as stated. This argument retains the same U, actual prior, initial
label and every original jump. It does not need the ordinary spatial
posterior to have a sharp modulus, and it does not improve the sign of
SFT's still explicit remaining macroscopic combination.

The final provenance section correctly distinguishes the inherited OLU
capped finite-channel-count argument and its original-law tag limit from
the new weighted, actual-row-canceling expanding-ball source and quantitative
spatial trace. Its OVP limitation is also appropriate: a reciprocal square-
root logarithmic risk bound alone is not a separately proved full absolute
microscopic current bound for an arbitrary spatial-color dynamics.
