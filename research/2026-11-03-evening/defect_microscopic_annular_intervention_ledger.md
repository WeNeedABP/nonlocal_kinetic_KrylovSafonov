# Exact microscopic annular intervention and the remaining spatial trace

Date: 2026-11-03. Author: `/root/defect`.
Status: complete finite-annulus change-of-law and smooth-observation bounds;
independent audit requested. Abbreviation: MIL. The coarse spatial decoder
trace is not proved.

This records the concrete microscopic experiment proposed by root after
LRV. It distinguishes a robust comparison of already smoothed laws from
the additional assertion that a nearly pure actual label survives that
smoothing. The distinction remains essential even when receiving energy
is transferred to the intervention law exactly.

## MIL1. Actual normalized truncated law on one microscopic slab

Fix `0<sigma<2`, `0<R<=1`, and a slab `[s,s+H R^2]`, where H is a fixed
positive number. Let P be an actual kinetic law with `X'=V`, no continuous
velocity martingale, zero symmetric drift, and predictable even row

\[
 n_t(dw)=R^{\sigma-2}k_t(w)|w|^{-d-\sigma}
                                      1_{|w|\le R}dw,
 \qquad\lambda\le k_t\le\Lambda.                  \tag{MIL1}
\]

The immutable label I and the starting phase are available at time s.
Take a fixed `delta in (0,1/2)`. On the annulus
`A_(delta,R)={delta R<|w|<=R}`, replace k by the common deterministic
lower multiplier lambda; leave every smaller jump row unchanged.
Denote the resulting law by Q_delta.

The annulus has finite rate. Its standard counting-measure likelihood is

\[
 L_t=\exp\!\left(\int_s^t\!\int_A(k_r-\lambda)
                       R^{\sigma-2}\nu(dw)dr\right)
             \prod_{\substack{s<r\le t\\\Delta V_r\in A}}
                       {\lambda\over k_r(\Delta V_r)}.
                                                               \tag{MIL2}
\]

It is a true martingale on this finite slab: both the old and new annular
rates are uniformly bounded at fixed R, delta, and horizon. Standard
finite-count conditioning, or the bounded-intensity exponential martingale,
proves its normalization. Its product factors are at most one, so

\[
 0\le L_t\le L_\delta:=\exp(C H\delta^{-\sigma}),
 \qquad E_P[L_{s+H R^2}\mid\mathcal F_s]=1.          \tag{MIL3}
\]

The constant is independent of R because the normalized annular rate is
`O(R^(-2)delta^(-sigma))`. In particular Q_delta has the same initial
phase/label law as P. The new row is still even and satisfies the same
continuous truncated lower bound.

For every nonnegative path functional Y,

\[
                       E_{Q_\delta}Y\le L_\delta E_PY.
                                                               \tag{MIL4}
\]

This applies directly to a previously established copied-predictor error.
It does not require dividing by a sharp-profile exponent or threshold.
It does not create that copied error if only an unobserved one is known.

## MIL2. Actual receiving energy is transferred to the new law

Let `0<=c(t,x,v)<=1` be one common receiving profile. Write

    e_P(t)=E_P|c(t,Z_t)-I|^2,
    E_P^jump=E_P integral_s^(s+H R²) Gamma_(n_t)c(t,Z_(t-))dt.

Since the new row `n_t^Q` is no larger than the old one at each retained
history, MIL4 yields

\[
 \sup_t E_{Q_\delta}|c_t-I|^2\le L_\delta\sup_t e_P(t),
 \qquad
 E_{Q_\delta}\int\Gamma_{n_t^Q}c\,dt
                              \le L_\delta E_P^{\rm jump}.
                                                               \tag{MIL5}
\]

These are genuine own-law receiving and fidelity estimates, not an
unjustified occupation transfer. The original row functional is retained
under the likelihood before the pointwise row comparison is used.

If c has the original semimartingale decomposition `dc=dN+dB` with B
continuous, the exact additional Q_delta drift is

\[
 dB^Q=dB+\left[\int_A(\lambda-k_t(w))R^{\sigma-2}
                            \Delta_wc\,\nu(dw)\right]dt.
                                                               \tag{MIL6}
\]

There is no continuous covariation correction from the purely jump
annular likelihood. This drift is not set to zero. Cauchy--Schwarz gives
the explicit, finite bound

\[
 E_Q\operatorname{TV}(B^Q)
 \le L_\delta E_P\operatorname{TV}(B)
             +C\sqrt{H\delta^{-\sigma}L_\delta E_P^{\rm jump}}.
                                                               \tag{MIL7}
\]

The local velocity posterior estimate LRV only needs MIL5 and the new
row's lower bound; it does not need to treat MIL7 as a linear-alpha source
estimate.

## MIL3. An exact coupling to the annular-only additive reference

Under Q_delta the annular jump measure has one deterministic compensator

    lambda R^(sigma-2) 1_A nu(dw)dt

relative to the full retained filtration. It is therefore a Poisson random
measure with future increments independent of the starting history. Use
this very annular measure, with the same starting phase and I, to define
an annular-only additive kinetic path `(X^A,V^A)`. Delete the smaller
jumps only in this comparison path, not in the actual Q_delta law.

Let M be the actual Q_delta compensated martingale of marks `|w|<=delta R`,
started at zero at s. Then pathwise

\[
       V_t-V_t^A=M_t,\qquad
       X_t-X_t^A=\int_s^tM_rdr.                     \tag{MIL8}
\]

The symmetric compensator contributes no drift. Its quadratic variation
rate is at most `C delta^(2-sigma)`, since
`R^(sigma-2) integral_(|w|<=delta R)|w|^2 nu(dw)
 =C delta^(2-sigma)`. Consequently Doob and the deterministic time integral
give

\[
\begin{split}
 E_Q\sup_{s\le t\le s+H R^2}|V_t-V_t^A|^2
                  &\le C_H\delta^{2-\sigma}R^2,\\
 E_Q\sup_{s\le t\le s+H R^2}|X_t-X_t^A|^2
                  &\le C_H\delta^{2-\sigma}R^6.
\end{split}                                                    \tag{MIL9}
\]

The smaller martingale need not be independent of the annular jumps.
Indeed its feedback can read earlier annular marks. Independence is not
used anywhere in MIL8--9.

## MIL4. Smoothed colored laws are robust, with no profile modulus

Let G_R be an independent nondegenerate Gaussian in phase with covariance

\[
 D_R C D_R^T,\qquad D_R=\operatorname{diag}(R^3I,R I),
                                                               \tag{MIL10}
\]

where C has eigenvalues between two fixed positive constants. This includes
a fixed multiple of the microscopic kinetic Gaussian covariance, in
either the current or microscopically outgoing shear coordinates. The
allowed shear is `(x,v)->(x+theta R^2 v,v)` with bounded theta, equivalently
a bounded invertible map in the D_R-scaled coordinates. An arbitrary
fixed physical shear independent of R is not included. Couple both endpoint
observations using independent noises with this same density.

For two Gaussian translates the total variation distance is bounded by a
constant times the whitened displacement, truncated at one. Conditional
on the coupled paths, then averaged using MIL9, this proves

\[
 \boxed{\quad
 \|\mathcal L_Q(I,Z_t+G_R)
       -\mathcal L_Q(I,Z_t^A+G_R)\|_{\rm TV}
          \le C_H\delta^{1-\sigma/2}
 \quad}                                                        \tag{MIL11}
\]

uniformly on the microscopic slab. The retained label is part of the
joint law and is identical in the coupling. Conditional color versions
follow when their initial probabilities have a fixed positive lower
bound. A shear of the explicitly stated microscopic form changes only
the structural matrix C.

Thus any bounded readout AFTER this independent observation has a paid
comparison error. MIL11 does not compare arbitrary bounded readouts of
the unsmoothed endpoints. In particular it does not assert
`E|c(t,Z_t)-c(t,Z_t^A)|` is small; actual small spatial displacements can
cross a very rough decoder.

## MIL5. The local velocity trace and the spatial gap are distinct

Apply LRV on Q_delta with an independent compact velocity noise W_R.
Integrating its same-time inequality over the slab gives

\[
 \int_s^{s+H R^2}\!E_Q\operatorname{Var}(I\mid X_t,V_t+W_R)dt
 \le 2L_\delta\int_s^{s+H R^2}e_P(t)dt
                         +C R^2 L_\delta E_P^{\rm jump}.
                                                               \tag{MIL12}
\]

This is an actual alpha-free local prediction bound, with R-independent
intervention cost at fixed delta. The observation retains X exactly.
The new term required by the proposed coarse kinetic trace is the loss
caused by spatial smoothing at scale `R^3`, with the corresponding
kinetic correlation or shear. MIL11 says that already smoothed laws are
stable under deletion of the small residual. It does not say that this
new spatial smoothing preserves I.

There is a simple static continuous-kernel warning. At one time take two
equally likely atoms at the same X, with `V_0=0` and `V_1=3R`. Choose a
common smooth profile equal to zero on the R-neighborhood of the first
velocity and one on the R-neighborhood of the second. Under the continuous
truncated row, both source energies and both source errors are zero at
that instant. A Gaussian velocity observation of width comparable to R
nevertheless has a strictly positive Bayes risk, independent of R by
scaling. The overlapping Gaussian tails see both atoms. This does not
contradict LRV, whose compact-noise supports are disjoint in this example
and whose Gaussian version retains its true tail. It shows why actual
time evolution, rather than a static covariance or purity assertion,
must be used to bridge to the coarse observation.

## MIL6. Current endpoint of the experiment

The annular law, bounded likelihood, actual transferred receiving energy,
true new source, residual coupling and coarse smoothed-law comparison are
all explicit. The remaining assertion would need to pay the additional
spatial-copy Bayes risk through the ACTUAL microscopic dynamics. A
sequence of hypothetical receiving or convolved populations is not an
allowed replacement for that dynamics, because their source energies
have not been paid. Nor can a two-source ballistic endpoint be substituted
for its true feedback-perturbed endpoint and tested by the rough c.

No such spatial trace or target conclusion is claimed here.

Sources: LRV `defect_local_receiving_velocity_posterior_trace.md`, frozen
`6ee2e0170d00320ef99a06aff6275c1652e5b674`; BMK/CGL and the exact scope
receipt `defect_audit_bounded_jump_mesoscopic_krylov.md`. Root proposed
the microscopic annulus experiment; the law, estimates and limits are
reconstructed explicitly above.
