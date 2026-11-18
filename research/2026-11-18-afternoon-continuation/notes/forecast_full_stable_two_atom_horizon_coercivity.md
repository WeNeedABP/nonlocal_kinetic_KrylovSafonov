# FHK30 — Full stable-mark horizon coercivity for two exponential-height atoms

**18 November 2026, version 1.** Proved auxiliary theorem, independent audit requested. This extends HAC30 from a local Gaussian calibration to ALL original stable marks, arbitrary finite receiving height increments, arbitrary kinetic phase separation, and explicit polynomial dependence on the moderate-separation cutoff. The theorem uses an un-killed two-atom exponential experiment. It is NOT yet a general-population theorem, a hidden-seed observation theorem, or a full target resolution.

Sources: HAC30 c2fe564e6dccbd79b345dd53fe6240a75e1872eb; its audit ebd956afa6b3941bae0443d6534983c28e0942e2; TSCF30 dd10608b49a555db23ca074d8d8cd01980cc0523; GMA30 v2 8c7ffadac9ff6e1a08f14c2407714b2b68f6969f; SCF30 3401120582cbbfda9dae3f79984671181e4d4796. Root independently proposed making cutoff dependence polynomial and using the zero age-weight exponent.

## 1. Exact experiment, native increments, and statement

Fix one physical time. There are two complete latent records, with kinetic phase difference
\[
 (x,v)\in\mathbb R^d\times\mathbb R^d,
\]
positive masses \(\pi_i\), and sending heights \(H_i\). Let \(k>0\) be any fixed height multiplier and put
\[
 \bar\pi_i=\pi_i e^{-kH_i},\qquad
 \omega_0=1-p,\quad\omega_1=p,\quad0<p\le1/2,\qquad
 E_*=\bar\pi_0^{1-p}\bar\pi_1^p .
\]
These heights, masses, and the true receiving increments
\[
 \Delta H_i(w)=H_i(w)-H_i
\]
are the SAME for every prospective horizon. The actual even sending rows \(q_i(w)\) are also horizon-independent, with
\[
 \lambda\le q_i(w)=q_i(-w)\le\Lambda .
\]
The stable measure is \(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\).

The native height tangent is the one furnished by its compensated jump semimartingale. Any source-free decreasing-height clock is nonnegative for the exponential loss and may be retained or dropped. No receiving height is optimized or changed in the actual experiment; minimization over its possible numerical value below is only a lower-bound argument.

Write \(a=2/\sigma>1\). At observation age \(r\), use
\[
 L_r=(x+rv,v),\quad D_r=(rI,I)^{\mathsf T},
\]
\[
 \Omega_r=2\theta r^a
 \begin{pmatrix}
 r^2/(a+2)&r/(a+1)\\
 r/(a+1)&1/a
 \end{pmatrix}\otimes I_d .
 \tag{1}
\]
Let \(f_i(r,y)=\bar\pi_iG_{\Omega_r}(y-z_{i,r})\), and use the exact two-slot geometric risk
\[
 E_r=\int f_0^{1-p}f_1^p
     =E_*e^{-B_r},\qquad
 B_r={p(1-p)\over2}L_r^{\mathsf T}\Omega_r^{-1}L_r .
 \tag{2}
\]
Let \({\cal N}_r\) be its complete native original-mark current, including the genuine height tangent and excluding the Gaussian covariance derivative. Let
\[
 d_r=D_r^{\mathsf T}\Omega_r^{-1}L_r,\qquad
 {\cal D}_r=\theta p(1-p)r^{a-1}E_r|d_r|^2
 \tag{3}
\]
be the positive magnitude of that derivative.

Define
\[
 \Xi_{p,\sigma}
 ={(1-p)p^\sigma+p(1-p)^\sigma\over[p(1-p)]^{\sigma/2}}.
 \tag{4}
\]
For every \(X\ge1\), there is a structural constant \(c_{d,\sigma}>0\) such that the choice
\[
 \boxed{\quad
 0<\theta\le
 c_{d,\sigma}[\lambda\Xi_{p,\sigma}]^{2/\sigma}
                 (1+X)^{-(10/\sigma+3)}
 \quad}                                                   \tag{5}
\]
implies, for every \(0\le r_0\le R/2\),
\[
 \boxed{\quad
 \int_{r_0}^{R}({\cal N}_r-{\cal D}_r)\,dr
 \ge\int_{r_0}^{R}{\cal D}_r\,dr
              -C_\sigma E_*e^{-c_\sigma X}.
 \quad}                                                   \tag{6}
\]
Changing the fixed numerical margin in (6) changes only the constant in (5). No negative \(E_r/r\) clock is introduced. All constants are independent of \(k,H_i,\Delta H_i\), and the height field's derivatives.

The native integral can be positive infinite. All negative tangent cancellations are first made on a finite symmetric annulus, yielding the nonnegative expression below; this is the legitimate full-limit definition. Formula (6) is not a subtraction of two independently infinite quantities: the copy integral is finite.

## 2. Exact full-mark exponential reserve

Let
\[
 c_0=p,\qquad c_1=-(1-p),\qquad
 u_i(w)=-k\Delta H_i(w),\qquad \psi(s)=e^s-1-s.
\]
Gaussian integration at the actual active two-slot decision gives the exact paired expression
\[
 {\cal N}_r
 \ge {E_r\over2}\sum_{i=0,1}\omega_i
       \int q_i(w)
       [\,\psi(u_i(w)+c_i d_r\cdot w)
          +\psi(u_i(-w)-c_i d_r\cdot w)\,]\nu(dw).
 \tag{7}
\]
Equality holds for the jump/tangent block; the inequality only drops a favorable height clock.

For completeness, the receiving Gaussian ratio, averaged with the geometric overlap, is
\[
 {1\over E_r}\int f_0^{1-p}f_1^p
            {G_{\Omega_r}(y-z_{i,r}-D_rw)
                         \over G_{\Omega_r}(y-z_{i,r})}\,dy
       =e^{c_i d_r\cdot w}.
\]
The true exponential height multiplier is \(e^{u_i(w)}\). The compensated native height tangent subtracts \(u_i(w)\). In the symmetric pair, the remaining linear terms \(c_i d_r\cdot w\) cancel because the ORIGINAL row is even. This proves (7), with every true height receiver included.

In particular, the complete paired native current is nonnegative at every age. This fact is specific to this un-killed exponential experiment. It is not asserted for the tapered polynomial loss.

## 3. Exact horizon minimization and all stable marks

On any age interval \(J\), put
\[
 I_J=\int_JE_r\,dr,\qquad d\mathbb P_J(r)=E_r\,dr/I_J,\qquad
 C_J=\operatorname{Cov}_{\mathbb P_J}(d_r).
\]
For a fixed mark \(w\), the two numbers \(u_i(w),u_i(-w)\) are constants with respect to age. For a real random variable \(S\),
\[
 \inf_{u\in\mathbb R}\mathbb E\psi(u+S)
   =\log\mathbb E e^S-\mathbb ES,
\]
with the positive-infinite interpretation when the exponential moment diverges. Thus the two signs in (7) give
\[
 {I_J\over2}\log[
       \mathbb E_J e^{c_i d_r\cdot w}
       \mathbb E_J e^{-c_i d_r\cdot w}].
\]
For independent copies \(S,S'\),
\[
 (\mathbb E e^S)(\mathbb E e^{-S})
 =\mathbb E\cosh(S-S')\ge1+\operatorname{Var}(S).
\]
Consequently, using the actual lower row bound,
\[
 \int_J{\cal N}_r\,dr
 \ge{\lambda I_J\over2}\sum_i\omega_i
              \int\log(1+c_i^2 w^{\mathsf T}C_Jw)\,\nu(dw).
\]
The stable integral is finite and positive for every nonzero finite positive semidefinite matrix. Polar coordinates and its largest eigenvalue give
\[
 \int\log(1+w^{\mathsf T}Cw)\nu(dw)
       \ge c_{d,\sigma}(\operatorname{tr}C)^{\sigma/2}.
\]
Indeed the radial integral scales as the \(\sigma/2\)-power of its quadratic coefficient, is integrable at zero because \(\sigma<2\), and at infinity because \(\sigma>0\). Hence
\[
 \boxed{\quad
 \int_J{\cal N}_r\,dr
 \ge c_{d,\sigma}\lambda I_J
       [(1-p)p^\sigma+p(1-p)^\sigma]
                (\operatorname{tr}C_J)^{\sigma/2}.
 \quad}                                                   \tag{8}
\]
No physical mark was cut off. Tonelli applies to the nonnegative complete paired reserve. If a moment in the preceding log-mgf identity is infinite, the native lower bound is stronger.

## 4. Kinetic matrices, monotonicity, and total copy budget

Direct inversion of (1) gives
\[
 d_r={a+1\over2\theta}r^{-a}
             [(a+2)x/r+2v].
 \tag{9}
\]
For a scale \(R\), put
\[
 A_R={p(1-p)\over\theta}R^{-a}
                  (|x|^2/R^2+|v|^2).
 \tag{10}
\]
There are positive constants depending only on \(a\) such that
\[
 c_aA_R\le B_R\le C_aA_R,\qquad
 2^aA_R\le A_{R/2}\le2^{a+2}A_R .
 \tag{11}
\]

Let \(N=\left(\begin{smallmatrix}0&I\\0&0\end{smallmatrix}\right)\), and
\(Q_r=\Omega'_r-N\Omega_r-\Omega_rN^{\mathsf T}\).
The exact GMA matrix calculation gives
\[
 Q_r=2\theta r^{a-1}
 \begin{pmatrix}
 r^2(a-1)/(a+1)&r(a-1)/a\\
 r(a-1)/a&1
 \end{pmatrix}\otimes I_d\succ0,
\]
\[
 \Omega'_r\preceq {2a\over a-1}Q_r
              ={4\over2-\sigma}Q_r.
 \tag{12}
\]
Since \(L'_r=NL_r\),
\[
 E'_r={p(1-p)\over2}E_r
                 L_r^{\mathsf T}\Omega_r^{-1}Q_r
                                  \Omega_r^{-1}L_r\ge0.
\]
Therefore
\[
 {\cal D}_r\le C_\sigma E'_r,\qquad
 \int_0^R{\cal D}_r\,dr\le C_\sigma E_R.
 \tag{13}
\]
For distinct phases \(E_r\to0\) as \(r\downarrow0\). If the phases agree, the copy is zero and the theorem is immediate.

Equation (13) also gives the exact far-separation bound
\[
 A_R>X\quad\Longrightarrow\quad
 \int_0^R{\cal D}_r\,dr
       \le C_\sigma E_*e^{-c_\sigma X}.                    \tag{14}
\]

## 5. Polynomial, not exponential, observability on a moderate dyadic band

Consider the band \(J_R=[R/2,R]\) with \(A_R\le X\), \(X\ge1\).
Choose
\[
 \delta_X={c_a\over1+X}\le1/4,\qquad
 J_R^{\rm top}=[R(1-\delta_X),R].
\]
On this top layer, explicit differentiation of the quadratic exponent gives
\[
 0\le B_r-B_R\le C_aA_R\delta_X\le C_a,
\]
after fixing \(c_a\). Hence \(E_r/E_R\) is bounded above and below by positive structural constants. In particular,
\[
 I_{\rm top}\ge c_aE_RR\delta_X.
 \tag{15}
\]

The two vector-valued basis functions in (9) are \(u^{-a-1}\) and \(u^{-a}\), \(u=r/R\). Their covariance on \([1-\delta,1]\), under any probability density comparable to its uniform density, satisfies
\[
 \operatorname{tr}\operatorname{Cov}
       (A u^{-a-1}+B u^{-a})
       \ge c_a\delta^4(|A|^2+|B|^2).
 \tag{16}
\]
To see this explicitly, expand at \(u=1\). The linear and quadratic Taylor coefficients are
\[
 -(a+1)A-aB,\qquad
 \tfrac12(a+1)(a+2)A+\tfrac12a(a+1)B.
\]
Their coefficient matrix has nonzero determinant \(a(a+1)/2\). The centered \(L^2\) Gram matrix of \(t,t^2\) on \([0,\delta]\) controls
\(\delta^2|v_1|^2+\delta^4|v_2|^2\). The cubic remainder has norm \(O(\delta^3)(|A|+|B|)\) and is absorbed by choosing a fixed sufficiently small upper bound on \(\delta\). Comparable density preserves the bound through the variational definition of covariance.

Applying (16) to (9) gives
\[
 \operatorname{tr}C_{\rm top}
 \ge c_a\delta_X^4\theta^{-2}R^{-2a}
                           (|x|^2/R^2+|v|^2).
 \tag{17}
\]
The complete current is nonnegative, so (8) may be applied on the top layer and retained as a lower bound for the entire band. Combining (15)--(17) gives
\[
 \int_{J_R}{\cal N}_r\,dr
 \ge c_{d,\sigma}\lambda\theta^{-\sigma/2}
       \Xi_{p,\sigma}E_R
                \delta_X^{1+2\sigma}A_R^{\sigma/2}.
 \tag{18}
\]
The copy on the full band has the elementary upper bound
\[
 \int_{J_R}{\cal D}_r\,dr\le C_\sigma E_RA_R.
\]
Since \(A_R\le X\), this proves
\[
 \boxed{\quad
 \int_{J_R}{\cal N}_r\,dr
       \ge {\mathfrak K}_X
                    \int_{J_R}{\cal D}_r\,dr,\qquad
 {\mathfrak K}_X
 =c_{d,\sigma}\lambda\theta^{-\sigma/2}\Xi_{p,\sigma}
                        (1+X)^{-(2+3\sigma/2)}.
 \quad}                                                   \tag{19}
\]
Every loss in the cutoff \(X\) is polynomial.

We also need a lower bound on a moderate band's copy. The uncentered Gram matrix of the same two basis functions uses their value and first derivative at one, whose coefficient matrix is invertible. It gives
\[
 \int_{J_R^{\rm top}}|d_r|^2dr
       \ge c_aR\delta_X^3\theta^{-2}R^{-2a}
                                  (|x|^2/R^2+|v|^2).
\]
Together with the top-layer density comparison,
\[
 \int_{J_R}{\cal D}_r\,dr
       \ge c_\sigma E_RA_R(1+X)^{-3}.
 \tag{20}
\]

## 6. All ages, including a partial fine band

Partition \([r_0,R]\) into complete dyadic bands
\([R_j/2,R_j]\), \(R_j=2^{-j}R\), plus at most one lower partial band. The condition \(r_0\le R/2\) ensures at least one complete band.

The moderate complete bands \(A_{R_j}\le X\) form an initial segment, by (11). If there is a subsequent non-moderate tail, the last moderate scale obeys
\[
 A_{R_J}\ge2^{-(a+2)}X.
\]
By (13), the ENTIRE remaining copy below that scale is at most \(C_\sigma E_{R_J}\). By (20) it is therefore at most
\(C_\sigma(1+X)^3\) times the copy in that last moderate band; the sharper power two is unnecessary here.

If all complete bands are moderate, the possible lower partial band is contained in the next dyadic scale. Directly from (9), (11), and \(E_r\le E_{R_J}\), its copy is at most \(C_\sigma E_{R_J}A_{R_J}\). Equation (20) gives the same polynomial comparison with the last complete band. This argument also covers \(A_{R_J}\downarrow0\); no division by an unbounded inverse separation is introduced.

Consequently, whenever \(A_R\le X\),
\[
 \int_{r_0}^R{\cal D}_r\,dr
 \le C_\sigma(1+X)^3
       \sum_{\text{moderate complete bands}}
                         \int_{J_{R_j}}{\cal D}_r\,dr .
 \tag{21}
\]
Nonnegativity allows all other native contributions to remain unused as positive reserve. The choice (5) makes
\({\mathfrak K}_X\ge2C_\sigma(1+X)^3\). Summing (19) proves
\[
 \int_{r_0}^R{\cal N}_r\,dr\ge
                         2\int_{r_0}^R{\cal D}_r\,dr
 \quad\hbox{when }A_R\le X.
\]
When \(A_R>X\), use native nonnegativity and (14). These two cases give (6). A zero fine-age floor follows by monotone passage in the nonnegative native expression; the copy stays finite by (13).

## 7. Parameter dependencies and exact limitations

For \(0<p\le1/2\),
\[
 \Xi_{p,\sigma}\asymp_\sigma
       p^{\min(\sigma/2,\,1-\sigma/2)}.
\]
Thus the required small covariance is polynomial in the cutoff \(X\), with its dependence on \(p\) explicit. The theorem itself has ZERO adverse age clock. It does not require importing EXF's frozen \(\Gamma p E/r\) term into this complete native calculation.

The height multiplier \(k\), including a choice \(k=1/(c\alpha)\), does not enter the coercivity constants: every actual increment was minimized only AFTER the common-horizon integration. Its effect remains in the actual mass \(E_*\). If a separate barrier gives a mass bound polynomial in a coarse horizon for fixed \(c\), a polynomial coarse-horizon dependence on \(X\) is compatible with the absolute factor \(e^{-c_\sigma X}\). This is a conditional compatibility observation, not an assertion of the needed general-population theorem.

The following limitations are essential.

* The prior consists of two complete atoms. For general populations, the output integration of the active first variations is not the simple Gaussian ratio in Section 2. Age-dependent posterior pair weights cannot be substituted for the fixed two-atom overlap without proof.
* The observation here is pure Gaussian. Adding a hidden rare seed creates a mixture experiment; the same two-atom formula is not automatically preserved.
* The exponential receiving loss is un-killed. Actual stopping removals must be included before applying this result to a stopped law. A separately proved small removal estimate is needed; no gray or opposite receiver is erased here.
* The true folded/own height increments are arbitrary finite numbers shared across horizons. They are not replaced by gradients or by fitted affine values. This theorem therefore avoids ODP's derivative obstruction, but it does not certify the whole future PDE.
* No local diffusion approximation or physical mark cutoff occurs in (8) or in the final theorem. The full stable kernel and its original even rows are retained.

The concrete next question is whether HVP's general native horizon functional has an observability inequality that extends the covariance mechanism (8), with the same explicit control of horizon and mass constants.
