# Unequal original rows can make the exact Gaussian current decrease Brier risk

Date: 19 November 2026 UTC. Author: adjoint-duality workstream.
Status: exact instantaneous diagnostic, not a native target counterexample.

## 1. One unchanged original row and one honest current

Work in one velocity dimension, with two distinct source positions
x_0 and x_1, both source velocities zero. Give their incoming masses
m_i>0. Choose a positive bounded state coefficient A(x) with
A(x_i)=A_i and A_0 != A_1. The same original symmetric stable row is
k(x)|w|^(-1-sigma) dw, with k(x)=A(x)^(sigma/2), up to the common
normalization. Its Gaussian-mixture representation at clock mark q
has current Gaussian velocity covariance q A(x). Thus the two current
covariances below come from the actual source row. They are not chosen
after the observation.

Use immutable features identifying the source position. Velocity
marks preserve that position, so the feature is constant throughout
this current bridge and its square-root bridge birth is exactly zero.
This is an instantaneous incoming-law construction; it is not asserted
to be a pair of native normalized solution heights.

Let G_r denote the centred Gaussian density with ACTUAL variance r.
Fix spatial observation variance rho>0 and velocity observation
variance C>0. At a fixed original clock size q>0, the current fraction
0<s<=1 gives the two observed populations
\[
 n_i(s,x,v)=m_i G_\rho(x-x_i)G_{C+qA_i s}(v).
 \tag{D1}
\]
This is the same original-state observation for both colours. In
forecast coordinates it is obtained by applying the inverse common
forecast shear first; the current direction is then vertical.

## 2. Exact sign

Write n=n_0+n_1, beta=n_1/n, and
\[
 E(s)=\int n\beta(1-\beta)\,dx\,dv,\qquad
 {\cal F}(s)=\int n|\partial_v\beta|^2\,dx\,dv.
 \tag{D2}
\]
Direct Gaussian differentiation gives BOTH equations
\[
 \partial_s n_i={qA_i\over2}\partial_v^2 n_i
 =-{1\over2s}\partial_v(vn_i)-{C\over2s}\partial_v^2 n_i.
 \tag{D3}
\]
The second equality has the same coefficients for both colours.
The common dilation contributes zero to the integral of the
degree-one homogeneous Brier function n_0 n_1/(n_0+n_1). For common
heat coefficient k its derivative is 2k times the Fisher quantity
in (D2). Therefore
\[
                    E'(s)=-{C\over s}{\cal F}(s)<0.
 \tag{D4}
\]
The strict inequality follows because A_0 != A_1 and both spatial
Gaussian weights are positive. All integrals are finite at each
fixed C,q,s>0. This identity can also be verified by inserting D3
into the Brier first variation; no heuristic score comparison is used.

## 3. What it does and does not rule out

The exact original current contains a positive elliptic principal
Fisher term and its coefficient/score covariance remainder. In this
example the remainder is sufficiently adverse that their sum is D4.
The square-root bridge source is zero. Consequently there is no
unrestricted estimate that absorbs this whole adverse current into
a strict fraction of the positive original Fisher plus only that
bridge source, uniformly over honest incoming laws and original rows.

The example retains one state-dependent original stable row, both
literal source positions, the actual Gaussian clock mark, and both
features. It does not establish the corresponding obstruction for
the special native features: those satisfy additional solution,
source, separation and time-history constraints which D1 does not
claim. In particular it is not a counterexample to the exact Hölder
target or to a source-correlated inequality using those extra
constraints. It calibrates the additional information such a
sharpening must exploit.
