# Independent audit of the moving-age current and deterministic-floor family

Date: 2026-11-13 UTC. Auditor: /root/native_communication.
Candidate: RMC v1, exact blob 762bf747fe17cc3616d92d77489f8cb7b2b9f32b.
Intended source: notes/exact_moving_age_current_and_deterministic_floor_family.md.
Verdict: **NO_GAP_FOUND in the stated immutable source/parameter ledger,
observed comparison, deterministic-floor fine estimate, and conditional
comparison scope.** The heterogeneous current is not proved.

## 1. Exact sources independently checked

I read RMC in full and reconstructed its identities and estimates using:
- BSC v2 88882729ae4723847f06e644d59d3a4c33dbae9e, including its actual
  focal-leg TV lemma and full odd/tail conventions;
- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df, especially SAC18--23;
- PCB v1 baf9ee27beb960309a751597b31b319747d9d51a, especially PCB15--25;
- ROT v1 1df4bf61d566a1642e39b3f6d25026b573dea449 and its exact audit
  27ce8fc0247fea4f51768d21c8d5af1ca6dfdf42;
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc and TGL
  e667ac43b34b61b50d2e313fbb5fff8040d355d8;
- USL v1 25f466de084627b10a7087f61869d71e3cbd862d;
- HPT v1 58c0ca3bff86cb10b14414d3a658d63b5d6dd98f and the GAC
  comparison 369338011ea2f0a62edd4920776cbb9245f73264.

No changed future law, unobserved birth timestamp, or omitted physical
tail was used in this audit.

## 2. Source, seed, and both parameter derivatives

For each fixed ell,h, RMC1 is the actual seeded immigration/death mild
solution with seed mu_0. Its seed after elapsed c is e^(-c/h)mu_c.
Replacing it by an initial velocity-convolved seed would change the family.

Differentiation at FIXED c gives
\[
 h\partial_h[e^{-c/h}\mu_c]=(c/h)e^{-c/h}\mu_c,
\]
\[
 h\partial_h[h^{-1}e^{-a/h}]=(a/h-1)h^{-1}e^{-a/h}.
\]
The total mass is zero because the seeded recent law has constant mass.
Differentiating Gamma_ell gives exactly
\[
 \ell\partial_\ell\Gamma_\ell(w)
   =\Gamma_\ell(w)[-d+2m|w/\ell|^2/(1+|w/\ell|^2)].
\]
This bounded score has mean zero. The seed has no ell derivative.

The reverse physical source is (nu-B_ell)/h. Applying the homogeneous
Brier envelope at its OWN current posterior gives RMC4 with the signs
shown, including BOTH h'/h and ell'/ell terms. The physical/copy
current is precisely TBC's current under nu, with its paired PV
convention and true natural odd contribution.

The asserted local parameter legality is sufficient. For the same
fixed-ell count,
\[
 h|\partial_hL_h|\le C L_{2h}
\]
follows from |x-1|e^(-x)<=C e^(-x/2) and
x e^(-x)<=C e^(-x/2), including the seed. The ell score is bounded.
These yield local finite variation on positive parameter strips.

For h=tau/(1+z), z=log(1/tau), direct differentiation gives
h'/h=[1+1/(1+z)]/tau. No age derivative is missing.

## 3. The two actual source legs and the nonconvolved seed

I independently checked RMC6 as a three-law TV comparison.

Start at the ordinary actual phase at c-a and draw an independent
true source mark w~Gamma_ell. BSC's focal lemma for the reset state
compares its ACTUAL descendant to
X+(tau+a)(V+w)+W_tau with error C a/tau. Apply that same lemma to
the ORDINARY actual parent leg and then add independent tau*w.
Its endpoint is exactly B_ell(c)H_tau; its focal comparison is
X+(tau+a)V+tau*w+W_tau. The two focal laws differ only by scaling
the SAME Student source mark from tau to tau+a. Their colored TV
distance is C a/tau, uniformly in ell. All continuations are full
actual Q continuations. For a>tau the bounded mass gives the cap.

Integrating this bound against the exact exponential source age gives
C h/tau for h<=tau. The seed comparison costs at most 2e^(-c/h);
it cannot be removed at c=0. This proves RMC7.

At c=0 the convolved birth observation is the ordinary initial
observation plus an independent Lw. Data processing therefore gives
the FAVORABLE sign E(L)<=0 in RMC8. The source correctly avoids
inferring a similar inequality for a partially convolved mixture.

## 4. The transferred current has a real dilation and a different parent row

For B_ell(c)H_tau the independent velocity convolution produces
a(tau)Y with a=tau*ell. The unchanged actual parent remains (X,V).
Thus the row in the physical term of RMC9 is Q(t,X,V,w), NOT
Q(t,X,V+ell Y,w). Its full conditional posterior still includes
the latent Y in the observation experiment.

The scaling-score identity is exact:
\[
 (a'/a)E[\sigma_\Gamma(Y)(I-u)^2]
       =-2a'E[(I-u)Y\cdot\nabla u].
\]
This follows by integration by parts from
sigma_Gamma*Gamma=-div(Y Gamma). With ell=tau^(1/sigma),
a'/a=(1+1/sigma)/tau. The bounded score gives a critical B/tau
bound, not an integrable improvement. RMC11 is used on this
specified critical ell diagonal, not for arbitrary ell derivatives.

The scalar identity B_recent'=J_b+E' is exact because E is defined
as their difference. It accounts for the entire source and all
parameter changes. It does not identify the two different physical
rows/priors in RMC4 and RMC9.

The warning about the old moving denominator is correct:
G~1+z and |E|~epsilon/(1+z) leave a bare integration-by-parts term
of order epsilon*int dz/(1+z). Only the full residual dE-Gamma E dtau
would cancel it automatically.

## 5. Fixed deterministic floor and the weighted signed-potential cost

For a deterministic r, h_r=delta_r*tau with
delta_r=epsilon/(1+r), so h'_r/h_r=1/tau.
On the buffered fine strip c>=L0/2,
\[
 |E_r|\le C\delta_r+C e^{-c_0/\delta_r}.
\]
Multiplying by coefficient-one amplification O(1+r) gives O(epsilon);
the exponentially small term has the same uniform bound.

On the compact coarse strip J_b<=C0 B_birth, so
\[
 dB_recent\le C0 B_recent\,d\tau+dE_r+C0|E_r|d\tau.
\]
This avoids a 1/h comparison clock. Since h_r<=C delta_r,
the integrated seed layer costs C delta_r, proving RMC16.
The final coarse endpoint E_r(L)<=0 has the favorable sign in
the upper comparison.

On a horizon with int A<=K, the decreasing integrating factor W
obeys W(tau_f)<=C e^K(1+r) and
int qW=W(tau_f)-1. Integration by parts then bounds the fine endpoint
and the qWE_r term by C e^K epsilon. On the coarse strip one uses
the bounded C0 clock just obtained and the integrated seed bound.
Thus the conditional bare-dE comparison in RMC5 is valid.

For each deterministic r the bad horizon set may differ. Uniform
tightness of int A in (r,L), together with the SAME bounded coarse
face for every r, bounds its discarded coarse contribution uniformly.
This is a restriction on the final horizon integral, not conditioning
the physical dynamics on a clock event. Averaging deterministic r
is therefore legal.

## 6. Rotating Poisson bound with epsilon retained

At the fine endpoints h_z=epsilon*e^(-z)/(1+z). ROT's deterministic
scale-length bound gives W_Z<=B(1+Z)/epsilon, while E A_Z=Z including
the seed. Put x=epsilon W_Z/(1+Z), so 0<=x<=B and its intensity
integral is at most epsilon. The exact Poisson formula and the convex
bound on e^(theta x)-1 give
\[
 \log E e^{\theta\epsilon A_Z/(1+Z)}
 \le \theta\epsilon+(\epsilon/B)(e^{B\theta}-1)
\]
for EVERY theta>=0. This proves RMC17 with the full infinite core
and all tails, by positive finite truncations.

Chernoff at theta of order log K gives the tail
exp[-c epsilon K log(e+K)]. Integrating it once costs at most
C/epsilon and gives the stated expected excess
C n epsilon^(-1)exp[-c epsilon K log(e+K)].
The dyadic sum is at most C M/epsilon times this exponential.
RMC18 makes epsilon*K*log(e+K) a sufficiently large multiple of
log(e+M/epsilon), so the expected finite-range remainder is bounded.

The original correlated-threshold layer cake is unchanged.
The physical displacement Cauchy factor is
C sqrt((1+z)/epsilon); its exponentially decaying z integral is
bounded by C/sqrt(epsilon), which is absorbed by K_(M,epsilon).
The independent copy needs only its beta moment, as in ROT's audit.
This proves the immutable endpoint-population fine budget RMC19.

For M=alpha^(-rho1), R_-=alpha^(-rho0), and the displayed epsilon,
write L=log(1/alpha). Then
epsilon is asymptotic to (log L)^(-1/2),
K_(M,epsilon)=O(L/sqrt(log L)), and
log(M/R_-)=(rho1-rho0)L. Their ratio tends to zero exactly as claimed.

## 7. Same-field fine transfer and the alpha*M^3/epsilon work

PCB21 and SAC19 are genuinely uniform INTEGRATED-in-physical-age
bounds for every fixed pair ell,h. At each fixed endpoint z the
parameters are fixed while L is integrated and changed to c=L-tau_z.
Thus their use in RMC20 is valid. Integrating afterward in z costs
C d_j M, rather than the pointwise LCT loss C d_j M^2.
This statement does not improve instantaneous field work.

For bracket/curvature/kinetic-variation work, the available bound
at each fixed parameter pair, after integrating the physical age
(or its variation measure), remains C d_j/h.
At fixed tau, RMC first integrates its column over L, which is the
correct order. Then
\[
 \int_{\tau_f}^{\tau_0}
   (1+\log(1/\tau))\frac{C d_j}{h_r(\tau)}d\tau
 =\frac{C d_j(1+r)}{\epsilon}
       \int_{z_0}^{r}(1+z)dz
 \le \frac{C d_j(1+r)^3}{\epsilon}.
\]
The same calculation applies to variation measures by Tonelli/pushforward
in c=L-tau; no unproved pointwise variation density is needed.

After removing fixed-alpha classical errors, alpha*M^3/epsilon tends
to zero for rho1<1/3 and the stated slowly decreasing epsilon.
The weaker fine-variance transfer alone only needs rho1<1.
RMC explicitly distinguishes these two requirements.

## 8. Audit boundary

The exact current and signed-potential comparison above are stated for
the immutable Brier experiment. RMC20--21 separately transfer only the
FINE value face to the same F/U. They do not by themselves justify
multiplying a merely integrated live-to-bit fidelity error by an arbitrary
rough clock or transferring a whole signed physical current.

Every hypothetical physical/source/scale estimate still has to include
the actual native posterior, original heterogeneous row, dilation, full
negative physical square, and its own location-weighted errors.
RMC22 pays only the identified bounded-coefficient native work.
No claim of a closing heterogeneous-current bound, spatial overlap,
or target Hölder estimate is audited here.

The original target remains unresolved.
