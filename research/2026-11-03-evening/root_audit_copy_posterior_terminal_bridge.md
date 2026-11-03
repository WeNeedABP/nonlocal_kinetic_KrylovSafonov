# Reconstruction of the copied-posterior terminal-test bridge

Date: 3 November 2026. Reviewer: `/root`.
Candidate: `defect_copy_posterior_terminal_test_bridge.md`, exact
Git blob `88679e363b14bef4727aff52625aac92f1186ae0`.

**Verdict: NO_GAP_FOUND for CPT1--13 with the stated premises.**
I read the complete candidate and reconstructed the identities.
EMR was previously audited by root, ERC by communication, and EBC
by defect. For this review I also read the complete BAT source at
its exact blob `05940f0e05aa4980508ae862a37c20d92e6c699e`, checking
the actual weighted/source/stop and scale-floor inputs. This is
written LLM scrutiny, not formal verification. No projected common
evolution or target resolution is inferred.

## 1. Arbitrary bounded terminal tests are legitimate

ERC's mixed receiving-work proof uses only the terminal bound and
global kinetic alpha modulus. In its product formula the terminal
term for a different F becomes (i-c_tau)F, whose absolute value is
still bounded by the original wrong-color error. Thus the signed
label-to-profile replacement extends uniformly to the stated class
of F. EMR's generator split likewise never needs F=c_tau: it splits
Delta u_F into Delta(u_F-c)+Delta c at the same original receiver,
and pays the fine u_F term with the derivative estimate for F.

Replacing the unit terminal time by tau in a fixed positive compact
interval changes the exact age integral to 2 tau^(alpha/2)/alpha,
which is uniformly bounded by a structural multiple of 1/alpha.
All source, receiving-energy and continuity assumptions remain on
the same original c and original laws.

## 2. Back-smoothing is the correct Bayes readout

For the same positive finite population mu, write its copied color
densities p0,p1 and posterior b=p1/(p0+p1). The deterministic
readout F(x)=integral g_ell(y-x)b(y)dy lies in [0,1]. For binary I,
|F-I| is linear in F. Fubini therefore gives exactly

    integral |F(X)-I| dmu
      =integral [p0 b+p1(1-b)]dy
      =2 integral p0 p1/(p0+p1)dy.

This would not follow simply by inserting the unsmoothed posterior
b at X. The candidate correctly retains the additional convolution.
On the genuine alive event, H w W_eta dominates the original law
by the explicit positive factor (1-eta)/(1+R_*^2). Removing that
weight thus gives the stated ordinary original-law bound. The true
dead population costs its actual probability because the error is
bounded by one. No age-weight independence is needed.

The bound on the stable copy's L1 gradient gives Lip(F)<=C/ell.
Interpolating that bound with |Delta F|<=1 gives the exact exponent
alpha/(1+sigma), with coefficient (C/ell)^(alpha/(1+sigma)).
The copy-floor condition alpha log(1/ell)<=c_* makes this structural.
Independence of v then gives the required full same-time kinetic
alpha modulus. No observed-density lower bound is used.

## 3. The selected physical time is deterministic

An integrated risk bound on a fixed interval J leaves a deterministic
set of times with risk at most 2r_alpha/|J|. Selecting one such time
from the already specified law does not condition any physical path
on future success. The original MRP fidelity is valid at that
deterministic time. Conditioning on either initial color only costs
its fixed positive probability. Choosing the true stop so its death
mass is a small fixed number, and then fixing its constants before
alpha decreases, is the correct order. No hidden growing-radius
uniformity is being asserted.

## 4. Spatial continuation and projected characteristics

For a spatial terminal F, a velocity jump at remaining age h changes
the terminal free-flight center by h w. The additive characteristic
exponent integrates a h^sigma, so its exact continuation is
P^x_(a h^(1+sigma)/(1+sigma))F(x+h v), with the stable normalization
retained in CPT. A positive stable spatial density on a fixed ball
provides the common reference submeasure uniformly over the compact
initial geometry and positive terminal-time interval. Mixing starts
preserves the same lower measure. This assertion concerns only the
additive reference laws.

For the original process Y=X+(tau-t)V, the two deterministic
transport terms cancel and a jump w produces j=(tau-t)w. Pushing
the actual predictable compensator forward gives the factor
(tau-t)^sigma. The deterministic clock q removes that factor and
keeps the same bounds and increment evenness. Changing truncation
radii adds an integral of an odd function over an annulus, hence
zero; no large-jump first moment is needed. The remaining reference
clock is exactly h^(1+sigma)/(1+sigma), proving CPT13 and its signs.

The transformed coefficient still reads the original phase/history.
Equality of two projected coordinates therefore does not identify
their conditional rows or imply a common projected Markov evolution.
The note explicitly preserves this missing interface. It constructs
a lawful spatial terminal test and exact projected algebra; it does
not pay the signed continuation-error contrast or the unrestricted
kinetic regularity problem.
