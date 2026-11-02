# A logarithmic covariance-cone average cancels the common fine mass

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: exact geometric limiting lemma for CCF; independent audit
requested. The physical current/covariance-average interface remains
an additional obligation. No current bound or target theorem is claimed.

## CCC1. A fixed family with one fine limit

Use precisely CCF3--4 in one spatial and one velocity dimension:

    S=[[x,z],[z,y]]>0,
    phi(S)=x^(1/(beta+2))+y^(1/beta), beta=2/sigma,
    D_r=diag(r^((beta+2)/2),r^(beta/2)),
    nu=3 beta+3, m_*=nu-beta=2 beta+3,
    w(S)=phi(S)^(-m_*).

Let q(S) be a FIXED scalar covariance field, with well-defined traces
on the lateral positive-semidefinite boundary and enough local weak
regularity for CCF3 on each compact positive-radius shell. The field
may also depend measurably on a physical-time variable s in a finite
interval I. Assume, for fixed h if a cohort age is present,

    |q_s(D_r A D_r)|<=C_h(s),  C_h in L1(I),
    q_s(D_r A D_r)->q_0(s) as r->0,

for almost every s and almost every angular point A on BOTH the
radial surface phi(A)=1 and the lateral rank-one face. The respective
angular measures are the surface-vector/coarea measures induced by
CCF. They are finite. The common limit q_0 is independent of A.
No uniformity in h, Dini rate, or sign of q is required for this lemma.

The rank-one trace condition is substantive: a full-rank fine limit
alone does not imply it. Independent spatial Student smoothing and
the fixed velocity observation give a well-defined smooth trace at
each positive radius; a separate FFL-type argument must identify its
fine limit if this lemma is used on an actual coefficient family.

Write F_q(s,r) for CCF's radial flux. Scaling the y-component of
surface measure gives

    f_s(r):=r^(-m_*) F_q(s,r)
      =integral_(phi(A)=1,A>0) q_s(D_r A D_r) n_y(A)dS(A).

Consequently dominated convergence gives

    f_s(r)->c_rad q_0(s) in L1(I),
    c_rad=integral_(phi(A)=1,A>0) n_y(A)dS(A)<infinity. (CCC1)

## CCC2. Exact lateral scaling and Cesaro cancellation

The lateral flux has a logarithmic polar decomposition

    L_q(s;epsilon,R)=integral_epsilon^R l_s(r) dr/r,

where l_s(r) is a finite positive angular integral of
q_s(D_r A D_r) on the rank-one face. This follows by applying kinetic
dilation to the lateral surface-vector measure: its y-component
scales with degree m_*, exactly cancelled by w. In particular the
total angular mass is

    c_lat=m_* c_rad.                              (CCC2)

One can verify the normalization without choosing a lateral chart:
insert q=1 into the exact unweighted/weighted CCF divergence theorem.
The divergence is zero, the two normalized radial fluxes coincide,
and the remaining equality is
L_1(epsilon,R)=m_* c_rad log(R/epsilon).

The same domination and the common lateral fine limit give

    l_s(r)->m_* c_rad q_0(s) in L1(I).             (CCC3)

By the logarithmic Cesaro lemma, CCC1 and CCC3 imply

  (1/log(R/epsilon)) integral_I integral_epsilon^R
          [m_* f_s(r)-l_s(r)] dr/r ds ->0.          (CCC4)

Indeed, substitute r=R exp(-u). The two integrands converge in
L1(I) to the same limit as u->infinity and are dominated there;
their means over [0,log(R/epsilon)] therefore have vanishing difference.
The bounded radial endpoints in CCF3 divided by log(R/epsilon)
also vanish. Thus the exact conclusion is

  (1/log(R/epsilon)) integral_I
     integral_(epsilon<phi(S)<R,S>0)
            phi(S)^(-m_*) partial_y q_s(S) dS ds ->0. (CCC5)

The statement is a signed average. It does not bound absolute
variation, the unnormalized integral, or either positive bulk and
negative lateral term separately. CCF's bulk/lateral identity is
retained before the limit.

## CCC3. Difference from an unproved heat rectangle

For a fixed-h common-heat coefficient potential, finite ratio caps
give the needed boundedness. FFL can give the common fine coefficient
limit, including a rank-one Gaussian parameter, if the independent
spatial base tends to zero and the same fixed velocity observation
is retained. These statements must concern the same actual priors
and terminal/source convention; the lemma does not identify them.

CCF5's angular calibration with a radial cutoff supported between
2 epsilon and R/2 varies the coefficient family WITH epsilon.
It correctly disproves a uniform unnormalized bound. It does not
contradict CCC5 for one fixed actual family: a fixed family with
common fine limit zero contributes only o(log(R/epsilon)), however
slowly that fine limit is approached. The OHO common-heat oscillation
example likewise does not imply a nonzero signed Cesaro limit.

If a COMPLETE actual balance gave a covariance/scale-averaged signed
physical current bound after precisely this normalization, CCC5
would pay its normalized old-coefficient divergence term. Uniformly
paid state/source errors survive normalized averaging, and one could
then select good small-scale currents rather than prove their limit.
But that requires matching the covariance volume, clock intensity,
directional Fisher weights and physical entropy normalization in
the same identity. None is supplied merely by the geometric lemma.

In particular, arbitrary covariance averaging is not automatically
the actual retained-clock law. The remaining task is to establish
that interface, with all positive Fisher terms and time boundary
faces retained. The lemma only removes the claim that a common fine
limit is useless for EVERY normalization of the CCF bulk/lateral pair.

## CCC4. The entropy normalization is a separate scaling condition

There is a concrete obstruction to identifying CCC5 immediately with
an entropy average. Covariance volume in kinetic polar coordinates
has radial factor `r^(nu-1)dr`. Multiplication by `phi^(-m_*)`, with
`m_*=nu-beta`, therefore gives `r^(beta-1)dr`. The average of a
bounded fixed-h entropy with this SAME volume weight, divided by
`log(R/epsilon)`, tends to zero; it does not tend to its fine entropy.
The weight `phi^(-nu)` would give a logarithmic entropy average, but
a y-divergence has degree `-beta`, producing the different radial
singularity `r^(-beta-1)dr`. A real factor of degree beta from the
physical/time-leg identity is thus needed to match both roles.

Also, if the spatial Student background is chosen as a function of
`phi(S)`, its covariance derivative contributes an additional term;
the bare CCF identity does not differentiate only the Gaussian in
that case. One legitimate geometric application holds the spatial
background fixed while taking the cone fine limit, and only later
removes that background. Its physical-current significance still
requires the missing identity and uniform bounds.

Finally a normalized small-jump old coefficient with its truncation
radius tied to r need not have a limit for an arbitrary measurable
kernel: the radial kernel can oscillate indefinitely between two
ellipticity-admissible values. Such a coefficient is not covered by
the common-fine-limit assumption merely because every individual
Gaussian observation is an approximate identity. These checks are
limitations of the proposed application, not of CCC1--5.
