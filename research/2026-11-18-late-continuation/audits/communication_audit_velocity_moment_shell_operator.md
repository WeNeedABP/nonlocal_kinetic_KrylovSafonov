# Independent operator audit of the smooth velocity-moment shell response

Date: 2026-11-18 UTC. Reviewer: /root/communication.
Candidate: ../notes/alternative_velocity_moment_shell_response.md,
VMR31 v1, frozen Git blob 2bf7abb926820e40dbe04412ee5fe4e3ce945a88.

**VERDICT: NO_GAP_FOUND in the direct operator estimates VMR2--VMR14.**
The conditional mean/covariance algebra VMR19--VMR21 is also correct,
conditional on the actual phase-entropy and Duhamel inputs specified by
the candidate. This review does not re-certify the upstream EAD phase
entropy theorem or enlarge its scope. Parent /root is separately reviewing
that actual-law application.

This is a separate-agent reconstruction. The reviewer read the frozen
source completely, then checked the subordinated Gaussian covariance,
the shifted final-velocity Fourier calculation, both frequency ranges,
and the entropy truncation. No numerical computation or formal verifier
was used.

## 1. Full kinetic Gaussian mixture

For a scalar symmetric stable velocity, represent it as a Brownian
motion subordinated by an independent positive \(\sigma/2\)-stable clock.
Conditional on that clock, both the velocity and its time integral are
linear Gaussian functionals. Their covariance is the stated Stieltjes
integral of \(((1-u),1)\otimes((1-u),1)\).

For any unit vector \((a,b)\), the sum of the minima of
\(|ar+b|^2\) on \([0,1/4]\) and on \([3/4,1]\) is strictly positive.
Otherwise the nonzero linear polynomial would have a zero in both
disjoint intervals. Continuity and compactness give a uniform positive
minimum. Multiplying by the smaller subordinator increment proves
VMR5 without a lower bound for the density of that increment.

The Laplace-transform formula proves all negative moments of the two
strictly positive clock increments. For a Gaussian covariance
\(\Sigma\), the \(L^1\) norm of a second derivative in direction \(e\)
is bounded by \(C e^T\Sigma^{-1}e\), since the derivative is the density
times a centered quadratic polynomial of the normalized Gaussian.
Mixture and the negative moments therefore give finite \(L^1\) second
derivatives of the full kinetic density.

The kinetic scaling sends the actual mark \((sw,w)\) to
\(s^{-1/\sigma}(w,w)\), proving
\(\|D_{(sw,w)}p_s\|_1\le C\min(1,|w|^2s^{-2/\sigma})\).
Its integral over all positive lags is \(C|w|^\sigma\), since
\(\sigma<2\). The shear preserves phase Lebesgue measure and the
projection has norm at most \(\|\psi\|_\infty\). Thus VMR2 holds on
the complete real phase space with no independent-final-velocity
replacement.

## 2. Shifted velocity-frequency estimate

The forward kinetic Fourier formula transports the source velocity
frequency to \(\eta+s\xi\), while the damping factor is
\(\exp[-a\int_0^s|\eta+r\xi|^\sigma dr]\). Applying the original
velocity difference before propagation therefore produces
\(\cos(w(\eta+s\xi))-1\), exactly as in VMR8. Projection against
\(\psi\) gives \(\widehat\psi(-\eta)\); the temporal convolution
contributes only the unit-modulus factor \(e^{-i\omega s}\).

For \(\xi>0\), the variable \(u=\eta+s\xi\) gives the Jacobian
\(1/N\). Among intervals of a given length, the integral of
\(|r|^\sigma\) is minimized by the interval centered at zero, so
VMR9 holds uniformly in the initial frequency. Reflection treats
\(\xi<0\).

The elementary identity \(1-\cos a=2\sin^2(a/2)\) gives VMR10 after
splitting \(u=(u-\eta)+\eta\). Set \(h=N^{1/(1+\sigma)}\).
The damping is bounded by
\(\exp[-c((u-\eta)/h)^{1+\sigma}]\), and its finite polynomial moments
give VMR11.

For clarity the first term, multiplied by \(M^\sigma\), is

\[
 M^\sigma h^{-\sigma-1/2}\min((h/M)^2,1).
\]

On \(1\le h\le M\), it equals
\(M^{\sigma-2}h^{3/2-\sigma}\); on \(h\ge M\), it is bounded by
\(M^{-1/2}\). Taking the maximum yields exactly the two branches of
\(e_\sigma(M)\). The shifted term is bounded by
\(\eta^2M^{\sigma-2}\le\eta^2e_\sigma(M)\).

Cauchy--Schwarz in \(u\) uses the whole one-dimensional velocity
Fourier \(L^2\) norm, independently of \(\eta\). Integrating \(\eta\)
is legitimate because
\(\int(1+\eta^2)|\widehat\psi(\eta)|d\eta<\infty\).
There is no pointwise restriction of a higher-dimensional Fourier
\(L^2\) function to a lower-dimensional set.

For \(|\xi|\le1\), the finite horizon gives the bound
\(C|w|^2(|\eta|+H)^2\) for the cosine factor. Cauchy--Schwarz in
\(\eta\) and translation invariance of the velocity-frequency norm
give \(C_{H,\psi}|w|^2\). This is dominated by the claimed
\(M^{-\sigma}e_\sigma(M)\). Time/space Plancherel completes VMR3.

## 3. Entropy truncation and moment algebra

For \(f\ge0\) with unit phase mass at almost every time,
the part \(f1_{\{f\le L\}}\) has squared \(L^2\) norm at most \(LH\).
The complementary \(L^1\) mass is at most
\(\mathcal E(f)/\log L\). A bounded arbitrary multiplier depending
on the actual mark may be inserted before each operator estimate.
Minkowski's inequality over the shell is sufficient: its rate is
\(CM^\sigma\), while
\(\int_{E_M}|w|^\sigma\nu(dw)\) is a structural constant.
Thus VMR13 and VMR14 follow with no regularity assumption on that
multiplier.

For the application, the identities

\[
 A|m-m_*|\le |B-B_*|+B_0|A-A_*|,
\]
\[
 A|\Sigma-\Sigma_*|
 \le |C-C_*|+2B_0|B-B_*|+3B_0^2|A-A_*|
\]

are correct when the weighted velocity lies in \([-B_0,B_0]\).
They use the reference normalized moments only where \(A_*>0\),
as ensured on the stated interior compact by positivity of the
additive reference density. Its positive conditional variance then
has a positive compact minimum, yielding the covariance tail bound
from the asserted moment convergence.

The new operator argument is valid independently of whether a
particular actual law is known to supply the entropy input. The
candidate explicitly imports that input for its finite-shell class
and explicitly leaves dense infinite cascades unresolved. This
review preserves those distinctions.

