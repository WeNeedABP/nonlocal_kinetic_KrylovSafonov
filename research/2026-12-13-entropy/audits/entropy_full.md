# Independent adversarial audit of the entropy bound

**VERDICT NO_GAP_FOUND**

The sufficient condition in the specified manuscript survives my checks, including equality at its numerical upper boundary. This verdict concerns that theorem and the implications it uses. It does not resolve the launch question for every order and ratio.

## Object and provenance

I read the entire manuscript and the target in the packet and launch message. I used the indicated mathematical sources directly, without another review or a presumed outcome. I recomputed the Git blob IDs on the files, with the following results. The manuscript SHA-256 is `9793046839ad92382a0bfb904d0259548c04e9932eb6e36f1e68ab3509eabc80`.

| File, relative to the workspace | Git blob |
|---|---|
| `work/gates/launch_message.txt` | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |
| `research/2026-12-13-entropy/audit_packet.md` | `1c5108724154784b60b53c803791240261e1b0ce` |
| `research/2026-12-13-entropy/proof/entropy.tex` | `fa03b0f9115f0c6a63604576085725bd1b5ca2c6` |
| [O] `research/2026-12-13-characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| [E] `research/2026-12-13-explicit/proof/directional.tex` | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| [T] `research/2026-12-13-thresholds/proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| [A] `research/2026-12-13-endpoint/proof/endpoint.tex` | `7653f4d78b71301fa61f129ef9e7995975aae11b` |

I checked the reduction in [O] from the overlap hypothesis to the original estimate, the arguments from (10) through the end of [E], the critical-ratio convention in [T] §6 and the older width in [A]. The manuscript supplies its own partition argument. I did not rely on the proof of the older sufficient condition, the contrast-dependent calculation preceding (10), or the sharp modulus or converse parts of [O].

## Target and the overlap implication

The transformation \(k=|w|^{d+2s}K(t,x,v,v+w)\) gives exactly the stated senderwise evenness and bounds. The original open spatial and velocity balls, the full receiving domain, the sign of transport, the essential norms and the Euclidean interior norm agree. \(D=2d+1\) in this manuscript is a dimension. The domain is denoted by \(\mathcal D\). The order restriction becomes \((1-s)D\log D\le10^{-8}\). Each finite positive pair of bounds is handled separately. Neither the exponent nor the estimate constant is claimed uniform as their ratio diverges. This does imply \(R_c=\infty\) there in [T]'s terminology.

I reconstructed the needed direction of [O] Theorem 1 as follows.

* Its tests include the time of observation. The annular process class of the manuscript contains all its binary tests and is closed under the boosts, rotations, and kinetic dilations used in the argument. At equal bounds the additive background alone suffices. No process representation for the given rough PDE kernel is needed.
* Uniform time-position overlap forces uniform terminal phase overlap. For a smooth annular rule and terminal test nearly attaining common mass \(b_0\), the complementary backward expectations \(u_i\) have terminal squared costs at most \(b_0+\varepsilon\) for their respective laws. Applying the jump formula to their squares bounds the integrated squared jump increments by the same amount. On \(|V|\le H\), the kernel to \(B_H\) dominates \(\lambda(2H)^{-d-\sigma}\). Thus the expectations of the velocity averages of \(u_i^2\) on \(B_H\) cost at most \(C H^\sigma(b_0+\varepsilon)+C H^{-\sigma}\). The averages sum to at least \(1/2\) pointwise. Optimizing gives the upper bound \(C\sqrt{b_0}\) on observed overlap. Smooth excesses approximate an annular rule in the two occupation-weighted proposal measures. Counting the first discrepancy under shared proposals controls both terminal laws in variation. The smooth backward functions used here are justified by the sheared additive evolution and bounded finite-rate perturbation in [O] §2.
* For failure at exponent \(\gamma/p\), [O] §5 normalizes an almost maximal weighted kinetic quotient to a gap of one. With \(L_j=b_j/r_j\to\infty\), the gap before dividing is \(D_j\gtrsim S_j L_j^{-\gamma}\), where \(S_j\to\infty\). Backward time and reflected space make the residual for \(\mathcal T+L_k\) of size \(O((r_j^\sigma+L_j^{-\sigma})/D_j)+o(1)\). This goes to zero, as does the cost of an exit including an overshoot on any fixed horizon. The original right side need only be essentially bounded. Clipping receiving values changes the equation only on a null set by Fubini. On the cutoff function the extremal integrals of the paired differences and the transport derivative are continuous. The residual interval estimate therefore extends everywhere on the closed sender region. Truncating the excess and interpolating the extremal even selectors realizes one Borel annular rule throughout the region.
* The stopped gap has expected excess above one bounded by \(C\gamma+o(1)\) for **every coupling**, by the marginal maximal tails and the weighted growth bound. Marking background jumps to a uniform absolute velocity in \(B_1\) supplies a fixed common submass of time and post-velocity with both positions bounded. On this part the expected signed gap is at least its mass minus \(C\gamma+o(1)\). This yields a deterministic simultaneous, equal-velocity pair of positive separation for small \(\gamma\). Rescaling the unit-separation experiment into this pair needs only an upper bound on separation to bound the horizon. Each transformed rule is annular even if the separation tends to zero. Coupling the terminal laws now forces their infimal overlap to be at most \(C\gamma\), contradicting a fixed positive lower bound for sufficiently small \(\gamma\). This uses the open core, since the time cap can be taken strictly below one for each violating pair.

The local classical convention matters here. [O] uses local first derivative bounds, continuity of transport and locally uniform vanishing paired absolute small-increment tails. The usual interior classical regularity specified in the manuscript suffices. No such bounds enter the constants, and there is no exterior regularity assumption. I would not extrapolate the argument to a weaker interpretation requiring only existence of a pointwise principal value.

## Occupation, prediction and the determinant

For an arbitrary starting probability, Taylor integration along the segment has weight \(1-a\), giving the factor \(1/2\) in the trace and lower bounds. The paired compensator vanishes on each annulus. The two endpoint laws and the two large-jump measures have exactly the stated total mass bound. The compact test has bounded transport derivative, so even an initial law without moments poses no problem.

Freeze the shifts. Positivity gives \(\mathbb E_j A_{j+m}\preceq A_j\), with inequality needed because descendants of zero occupation mass can carry matrix mass. In the previous predictor coordinates the two cap inequalities and the inverse inequality are scalar comparisons. In particular \(\mathbb E U_j\preceq 2KI\). For \(Y_j>2\) the ratio in lines 238–240 is bounded by \(1/2+1/(2C_0) < e^{-1/2}\) after division by \(1+d/C_0\). Iterating with the exponential count weight and using \(d/C_0<\epsilon/4\) gives an exponentially small exceptional probability for more than \(\epsilon N\) failures.

The fragile determinant step is valid without simultaneous diagonalization of the predictors. With \(T=H^{-1/2}U_j^{-1/2}\) one has
\[
T(A_j+cU_j)T^\top=I,\qquad
\mathbb E_j M\preceq I-cH^{-1}.
\]
Thus \(W_{j+m}/W_j=\det(M+P)^{1/(2d)}\). Iterating the cap and conjugating the conditional expectation bounds \(\mathbb E_j\operatorname{tr}P\) by \(2cd+C_0^{-m}J\), where \(J=\operatorname{tr}(I-\mathbb E_jM)\). Squared weighted AM–GM on the square roots leaves the weighted variance. Its pairs with the extra one alone give \(\|Z^{1/2}-I\|_F^2/(4d)\). For ordered eigenvalues, the squared distance between the two lists of square roots for \(M+P,M\) is at most \(\operatorname{tr}P\). This proves the stated factor \(1/2\) and subtraction of \(\operatorname{tr}P\) in lines 283–287. Substitution leaves a coefficient of \(J/d\) besides \(-G_j/(8d)\) equal to \(-3/8+3C_0^{-m}/4\le0\).

Iterating along each of the 64 residue classes gives the exponential estimate using just its final \(W\) floor. One may bound the number of steps by \(N\). The exponent remaining after the floor is at most \(-0.05\Delta LN\). The loss is strictly decaying at each fixed \(\Delta>0\). Numerically,
\[
d\Delta L\le 1.024\cdot10^{-5},\qquad
8dm(0.35\Delta L+2c)
\le512(0.35\cdot1.024\cdot10^{-5}+3^{-23})<0.001836.
\]

## Geometry and exceptions

The matrix cap implies the operator bound \(\|L_i^{-1}L_j\|\le D^{-506(j-i)}\) by congruence. The time-to-position term has the extra ratio \(h_j/h_i\) and the normalized difference of bin centers has norm at most \(\sqrt d\). These give the stated sup-norm diameter bound. The inverse single-step map costs at most \(4D\sqrt{C_0}b^{3/2}\). The physical tile volume before cutting is \(h_j^{1+d}\det(L_j)^2=h_j^D\det U_j\).

At a fixed point, conditional on prior shifts, the time and velocity shifts are fresh and the independent spatial shift follows the choice of centers. Thus the face distances are independent with the claimed law. The exponential moment of each inherited bad-level count is at most \(1+8(e-1)D^2\kappa/(1-e\alpha)\le1+20D^2\kappa\). Here \(40D^2\kappa=40D^{-10}<1/(128D)\) for \(D\ge3\). The count exceeding \(\epsilon N\) is exponentially unlikely. The all-level margin fails with probability at most \(2D(N+1)b^{-\epsilon N}\). Passing to cells where fewer than half the points have that margin costs at most another factor \(2(N+1)\) on average. The perturbation radius for the matrix floor works since
\[
0.55-1/2-6/1024=0.044140625>\epsilon .
\]
Velocity translation preserves the selected bin at every ancestor and hence does not change the spatial coordinates there. The resulting lower bound on \(A_j\) gives a determinant-root floor with exponent \(0.275\Delta\), enough for \(0.3\Delta\) at large \(N\). Summing the inverse cap geometrically gives the claimed \(U_j\) floor. These events can be intersected after the frozen-partition bounds. Conditioning the martingale estimates on the good margins would not be justified and is not used.

## Heat comparison and conditional entropy

The Gaussian score gives \(D_y^2 w_l\succeq-R_l\), so the minimization has a unique smooth optimizer. At it \(\nabla f_l=2R_l(\xi-y)\) in phase. Direct inversion gives \(J^\top R_lJ=2H^{-1}/l\). The two linear terms in \(R_l'\) cancel the transport discrepancy. The quadratic term removes half the logarithmic gradient square. Moving the optimizing competitor in directions \(JH^{1/2}e_i\) while moving the argument in \(JH^{1/2}M^{1/2}e_i\) costs exactly \((4/l)\|M^{1/2}-I\|_F^2\) after summation. This works also for singular \(M\).

At \(l_0\), the sum of the three error bounds is at most \((1+D)b^{-11/2}+D^{17/2}b^{-1/2}+D^{17}b^{-1}<1\). The smoothing and transport commutator together cost at most \((1+4\tau)\sqrt D b^{-7/2}\). The integrated upper Hessian, gradient and third derivative bounds follow from \(\log(u/l_0)\le10L\), integration of \(l^{-1/2}\), and \(2\tau M_0(5b^8)^3\le b^{25}\), respectively. Here \(2DL\le D^9\) already at \(D=3\), and the ratio decreases thereafter.

The rescaled weak inequality follows by the shear and by congruence of the Hessian with \(U_j^{-1/2}\). The omitted bad parents for the remainder measure cost at most \(b^{30}B(\mathbb R^D)\sum_{j\ge\epsilon N} b^{-j}\). A selected child or grandchild is full because its diameter is much smaller than the margin at the point of intersection. Twice enlarging by the smoothing radius in parent coordinates adds at most \(32D^2 C_0/b\) in grandchild coordinates. The factor in volume is at most \(\exp(64D^3 C_0/b)<2\). The enlarged support stays in its child and within the region where the parent cutoff equals one. The cancellation \(|Q|e^{Z_j(Q)}=|C|\mu(Q)/\mu(C)\) holds on every positive-loss grandchild. The enlarged maximum and convolution therefore cost at most \(2|C|\) for the integral of \(e^F-1\).

For the duration average of the terminal logarithm, on the extended slab the precision and its time derivative have operator norms at most \(9D^{24}l^{-3}\) and \(24D^{24}l^{-4}\) by the displayed inverse. With displacement norm at most \(3\sqrt D\), this gives the stated \(D^{36}\tau^{-4}\) bound on each log derivative, including time. The oscillation is at most \(4D^{-28}<\log 2\). The extension has mass \(5/2\), so averaging \(P_u^H(e^F-1)\) costs at most \(2\cdot2\cdot(5/2)=10\). Jensen gives \(\log 11\), also on the starting points required after smoothing.

For the matrix replacement, on occupied descendants the average is exactly \(H^{1/2}M H^{1/2}\). The oscillation cost times trace, divided by \(b^{-2}\), is bounded by \(8D^{-4705}\). On null descendants the sign requires an **upper** Hessian bound. Their total weighted trace with \(H^{-1}\) is \(J-c\operatorname{tr}H^{-1}\le J\). This fits the same energy budget without paying twice. The remaining product-rule error for the cutoff is at most \(6D^{-56}+16D^{-9.5}<1\). In particular \(\log11+2+b^{-2}+1<8\), proving the conditional bound in lines 569–573.

## Concentration, projection and positivity

Each parity gives a martingale difference sequence after freezing the shifts. The chord bound gives an exponential tail at \(0.005LN\) per parity. The total logarithmic loss coefficient is at most \(8/(1024\log3)+40(0.00184)+0.01<0.09072\). The discarded transitions total at most \(4\epsilon N+m+2\le5\epsilon N\) for large \(N\), counting the initial block, last block, predictor failures and both possible interiority failures. In telescoping the volumes, each missing determinant ratio costs at most \(C_0^d\). Markov's inequality on the trace removes probability at most \(2b^{-N/(1000d)}\). The net loss in the exponent is at most
\[
5/64+0.1+(5/128)(12/1024)+0.001<0.17959<1/4 .
\]
The intrinsic-ball inclusion uses \(\Delta<\epsilon\) and the position shear about the actual velocity. After the inclusion the bad-ball event is independent of the auxiliary shifts. Since \(4D\epsilon=1/16\) and \(d\Delta<10^{-8}\), the upper bound for the exponent in lines 753–756 is \(D+1/16-(3/4-10^{-8})/2<D-1/4\). Monotonicity between consecutive radii gives a positive exceptional power, possibly very small.

The maximal bound follows by counting large jumps and bounding the second moment of the compensated smaller jumps. Conditioning at a fixed time gives the slice estimate with constant \(6/c_1\) by integrating forward for \(c_1r^\sigma\). The law through time three covers all required times. Choose \(q>1\) with the three stated strict inequalities, using the newly obtained exceptional power. The exceptional contribution to the self-mass integral is bounded by that power of \(r\). Expanding one factor of the box convolution and summing the Gaussian shell majorants then gives exactly the asserted \(3(q-1)/4\) loss in the **power** of the norm.

In [E] §6 the first bound of (10) follows since \(q<4/3\). For the transport derivative the Gaussian commutator and the paired small marks each cost \(Cr^{-\sigma}m_{2r}\), while the larger translated marks cost \(Cr^{-\sigma}\|m_r\|_q\) in norm. The characteristic average gains \(r^{1-1/q}\) by the velocity slice bound \((r^\sigma|\xi|)^{-1}\lesssim r\) on the squared Fourier weight and interpolation with the bounded \(L^1\) operator. The resulting norm gain is \((q-1)/(4q)>0\) in the exponent, and undoing velocity smoothing costs a second decaying power \(2-pd(1-1/q)>0\). Summing dyadic shells gives a uniform cutoff bound for arbitrary starts. For tight starts, low-frequency equicontinuity follows by testing translates of the spatial kernel times the velocity cutoff. The maximal bound supplies both spatial and velocity tightness, giving full strong \(L^1\) compactness.

In [E] §7 the first selected jump has rate comparable to \(h^\sigma\) after averaging bounded pre-states and survival. The jump law allows the prescribed uniform post-velocity since the density lower bound is of order \(h^{d+\sigma}\). Future drivers restart independently. At \(r=h^{1/\sigma}\), a speed cube has mass at most \(C(hr)^d\). Its restricted rescaled observations have a bounded cutoff norm. The supports after undoing the boost have bounded overlap at each observation parameter in \([1,2]\), so \((hr)^{-d(q-1)}\sum p_j^q\) stays bounded. Integrating launch histories and translating the clock preserves the bound. The original occupation dominates the normalized selected measure times \(ch^{1+\sigma}\) because there is a single selection and the observation density is \(1/h\). The selected flight error is at most \(2Bhr\) and retention is uniformly probable conditional on post-velocity. Approximating a fixed positive-measure set in both \(L^1\) and \(L^{q/(q-1)}\) before fixing a sufficiently small \(h\) therefore gives positive mass uniformly in the sequence. This proves almost-everywhere positivity of each strong limit. Simultaneous strong convergence makes the integrated minimum continuous and rules out overlap tending to zero.

## Issues and limits

I found no blocking mathematical issue. Two editorial ambiguities are harmless. The cited standalone [E] file has numbered §§6–7 and equation (10), with no separate “Part II” heading. The letter \(c\) in the exceptional power at line 758 is newly quantified and need not equal the earlier regularization constant. The conclusion is confined to the stated near-one band under the local classical convention above. It gives no converse outside that band.
