# SGP30 v2 — fixed small Gaussian noise, rare Poisson power current, and complete physical marks

Status: proved auxiliary full-row conservative current and kernel-contrast estimates; independent audit requested. Native height/clock sources and true stopping receivers are not paid here.

This note uses RPG30 v2, DFG28 and GBC30. It keeps the Gaussian covariance at the SMALL structural amplitude required by DFG. It does not use RPG's different growing-noise-amplitude inverse-kernel regime.

## 1. Common observation and parameter conventions

Let \(0<\sigma<2\), \(n=2d\), \(D_r=(rI_d,I_d)^{\mathsf T}\), and
\[
 S_r=\operatorname{diag}(r^{1+1/\sigma}I_d,r^{1/\sigma}I_d),
 \quad N=\begin{pmatrix}0&I_d\\0&0\end{pmatrix},
 \quad Q_{\rm hom}=d(1+2/\sigma).
\]
Fix \(0<p\le1/3\), write \(a=1-2p\), and use
\[
 {\cal R}(f_0,f_1)=f^a f_0^p f_1^p,\qquad f=f_0+f_1.
 \tag{1}
\]
Choose a structural covariance amplitude \(\theta>0\), sufficiently small as in DFG28, and set
\[
 \Omega_r=2\theta\int_0^r u^{2/\sigma-1}D_uD_u^{\mathsf T}\,du.
 \tag{2}
\]
Its normalized covariance \(S_r^{-1}\Omega_rS_r^{-\mathsf T}\) is fixed and positive definite. The Gaussian Markov diffusion matrix
\[
 Q_r^\theta=\Omega'_r-N\Omega_r-\Omega_rN^{\mathsf T}
\]
is positive definite, and
\(0\preceq\Omega'_r\preceq[4/(2-\sigma)]Q_r^\theta\).

Choose the Student exponent \(M\) so large that
\[
 M>\max\{n/p,\ n+\lceil1/p\rceil,\ n+2,\ \sigma Q_{\rm hom}\}.
 \tag{3}
\]
Let \(q_M(u)=c_M(1+|u|^2)^{-M/2}\). Independently of every original input and bit, use the RPG seed
\[
 P_r=\sum_{s\le r}e^{(r-s)N}S_sU_s,\qquad
 \text{mark intensity }\zeta\,{ds\over s}q_M(U)\,dU,
 \quad 0<\zeta\le\zeta_0.
 \tag{4}
\]
The parameter \(\zeta\) stays fixed during every age/horizon current calculation. The actual observation noise is
\[
 Z_r=G_r+P_r,\qquad G_r\sim N(0,\Omega_r).
 \tag{5}
\]
Its density is \(K_r=G_{\Omega_r}*\operatorname{Law}(P_r)\). The original physical process, original row, and true jump marks are unchanged.

RPG's density proof applies with this fixed Gaussian amplitude. For the normalized density \(k_\zeta\) of \(S_r^{-1}Z_r\),
\[
 c_\theta\zeta q_M(z)\le k_\zeta(z)\le C_\theta q_M(z),
 \quad
 {k_\zeta(z-h)\over k_\zeta(z)}
 \le C_\theta\zeta^{-1}(1+|h|)^M=:A_h.
 \tag{6}
\]
Enlarge the fixed constant so that \(A_h\ge1\).

## 2. New Poisson-jump production of the RAW power risk

Let \(f_i\) be arbitrary finite nonnegative colored priors observed through \(K_r\), and let their total mass be \(m\). A new auxiliary mark is \(S_rh\), with \(h\sim q_M\), and has rate \(\zeta/r\). Write
\(f_i^h(y)=f_i(y-S_rh)\), and similarly \(f^h\). By convolution and (6),
\[
 f_i^h\le A_hf_i,\qquad f^h\le A_hf.
 \tag{7}
\]

The first variations of (1) are
\[
 {\cal R}_i={\cal R}\left({a\over f}+{p\over f_i}\right).
 \tag{8}
\]
The full incoming Poisson production is nonnegative, by concavity:
\[
 {\mathsf P}^{\rm CP}_{\cal R}(r)
 ={\zeta\over r}\int q_M(h)\int
 \left[\sum_i{\cal R}_i(f(y))\,f_i^h(y)
                   -{\cal R}(f^h(y))\right]dy\,dh\ge0.
 \tag{9}
\]
No receiving term is omitted in this identity. To upper-bound it, it is legitimate to discard its nonnegative last risk.

Since \({\cal R}/f\le1\),
\[
 \int {\cal R}\,{f^h\over f}\le m.
 \tag{10}
\]
For either color \(i\), use
\({\cal R}\le f^{1-p}f_i^p\), (7), and Hölder:
\[
 \begin{aligned}
 \int{\cal R}{f_i^h\over f_i}
 &\le\int f^{1-p}f_i^{p-1}f_i^h\\
 &\le A_h^{1-p}\int f^{1-p}(f_i^h)^p
 \le A_h^{1-p}m.
 \end{aligned}
 \tag{11}
\]
The Student moment required here is finite because
\[
 M(1-p)<M-n\quad\Longleftrightarrow\quad Mp>n.
\]
Consequently
\[
 \boxed{\displaystyle
 0\le{\mathsf P}^{\rm CP}_{\cal R}(r)
 \le {C_{p,\theta,M}\,m\,\zeta^p\over r}.}
 \tag{12}
\]
All auxiliary CP marks are included. This estimate uses the raw power entropy and does not require the unrelated finite-hinge restriction \(M/(q-1)<\sigma\).

A zero color gives zero risk and production. General inputs follow by common positive color mixing and the nonnegative production limit, or directly by restricting to the positive active colors.

## 3. The accumulated-seed transport is a separate term

The age derivative of the noise density has the exact decomposition
\[
 \partial_rK_r
 ={1\over2}\Omega'_r:D^2K_r
   +{\cal L}^{\rm CP}_rK_r
   -\operatorname{div}_y
       \int Nz\,G_{\Omega_r}(y-z)\,\operatorname{Law}(P_r)(dz).
 \tag{13}
\]
The last term transports the accumulated seed; it is not the new jump generator.

The independently frozen PST30 proof by repository_identity (blob 2e80b5334d8780fb3fd05042907d149b09a04bea) gives, for the raw risk (1),
\[
 |{\mathsf T}_{\cal R}(r)|
 \le {C_{p,\theta,M}\,m\,\zeta^p\over r}.
 \tag{14}
\]
For completeness, its mechanism is as follows. The absolute Gaussian score of the transport, multiplied by \(r\), is bounded by
\(w=C_\theta|S_r^{-1}P_r|\,|S_r^{-1}G_r|\).
The two noises are independent. Finite Poisson moments give
\(Ew^{1/p}\le C\zeta\), using (3). The total-density first variation in (8) costs at most \(mEw\). For a color \(i\), weighted Hölder and conditional Jensen give
\[
 \int f^a f_0^p f_1^p E[w\mid y,i]
 \le m^a m_i^p m_{1-i}^p(Ew^{1/p})^p.
\]
This proves (14). The independent note retains the full density-level transport identity and its boundary limits. Combining (12) and (14), both non-Gaussian age terms have absolute adverse budget \(C_pm\zeta^p/r\).

## 4. DFG's full physical row survives the independent seed

At every fixed age \(r>0\), each observed color density is a Gaussian convolution at covariance \(\Omega_r\), with the independent seed included in its latent prior. Therefore
\[
 D^2\log f_i\ \succeq-\Omega_r^{-1},
 \qquad D^2\log f\ \succeq-\Omega_r^{-1}.
 \tag{15}
\]
The seed may have heavy tails; Gaussian semiconvexity holds for every finite latent prior.

The original sender row still lies in \([\lambda,\Lambda]\), is still increment-even, and may depend on retained original history. In the observed row integrals, the independent seed is simply an extra latent variable carried unchanged through each ORIGINAL physical mark. All correlated-rate identities of GFC28/DFG28 thus remain exact. No Markov law on a substituted observed phase is asserted.

For \(h=D_rw\), define
\[
 \kappa_r=\|\Omega_r^{-1/2}D_r\|,
 \quad
 {\cal V}_{D_r}
 =\int {\cal R}\sum_{j=*,0,1}\alpha_j
       |D_r^{\mathsf T}(\nabla\log f_j-\nabla\log{\cal R})|^2,
\]
where \(f_*=f\), \(\alpha_*=a\), \(\alpha_0=\alpha_1=p\). The same complete physical stable-mark bound is
\[
 {\mathsf J}_{\rm phys}
 \ge c_*\kappa_r^{\sigma-2}{\cal V}_{D_r}
       -pC_*\kappa_r^\sigma E,\qquad
 E=\int{\cal R}.
 \tag{16}
\]
The constants are exactly those of DFG up to the coordinate change. They are independent of \(\zeta\). Every physical mark, including its full incoming gain, is included.

The actual backward Gaussian derivative at a fixed terminal horizon is
\(-\theta r^{2/\sigma-1}{\cal V}_{D_r}\).
Furthermore
\[
 \kappa_r^2={1+2/\sigma\over\theta}\,r^{-2/\sigma}.
 \tag{17}
\]
Choose the same sufficiently small structural \(\theta\) as DFG so that the positive term in (16) absorbs twice the Gaussian copy term. For an unchanged conservative original law with immutable bit, \(r=T-t\), equations (12)–(17) yield
\[
 \boxed{\displaystyle
 {dE\over dt}
 \ge\theta r^{2/\sigma-1}{\cal V}_{D_r}
       -{p\Gamma_*E\over r}
       -{C_p m\zeta^p\over r}.}
 \tag{18}
\]
Here \(\Gamma_*\) is structural and independent of \(p,\zeta\). This is a genuine extension of the DFG conservative full current to the rare-Poisson observation. It does NOT yet include moving-height weights or true deaths.

One may first use DFG's fixed positive color regularization. For each fixed \(\alpha,\zeta\) and age interval away from zero, pass that regularization to zero only after the complete currents have been included. This yields the integrated raw-power inequality; the retained Fisher term follows by its nonnegative localized limit.

## 5. Gaussian-mixture contrast bound with NO negative power of zeta

The mixed native product comparison in GBC depends on the kernel contrast
\[
 {\cal J}(K,K')={(K'-K)^2\over K'+K}.
\]
It admits a uniform Gaussian-mixture estimate stronger than the general polynomial shift bound.

For a fixed sending output, let
\[
 R_\pm={K_r(y\pm D_rw)\over K_r(y)},\qquad
 b=(D_rw)^{\mathsf T}\Omega_r^{-1}(D_rw).
\]
Gaussian-mixture semiconvexity gives \(R_+R_-\ge e^{-b}\). Set
\(j(R)=(R-1)^2/(R+1)\). Direct algebra gives
\[
 j(R_+)+j(R_-)
 =R_++R_--2
   +{4(1-R_+R_-)\over1+R_++R_-+R_+R_-}.
 \tag{19}
\]
The positive part of the last fraction is at most
\(4(1-e^{-b})\le4\min(b,1)\).
For every actual increment-even sender row \(q(w)\le\Lambda\), integration over ALL physical stable marks yields
\[
 \boxed{\displaystyle
 \int {\cal J}(K_r(y),K_r(y+D_rw))q(w)
             {dw\over|w|^{d+\sigma}}
 \le {\cal L}_qK_r(y)
        +C_{d,\sigma}\Lambda\kappa_r^\sigma K_r(y).}
 \tag{20}
\]
The operator on the right is the complete paired physical row. Its sign is retained. The error is a structural constant times \(K_r/r\), with no factor \(\zeta^{-c}\).

For clarity, the integral of the correction is bounded by
\[
 2\Lambda\int\min(\kappa_r^2|w|^2,1)
                          |w|^{-d-\sigma}dw
 =C_{d,\sigma}\Lambda\kappa_r^\sigma.
\]
Thus all small marks and all tails are controlled. Formula (20) holds first on paired finite annuli and then by the displayed integrable correction. The smooth kernel has the needed complete stable row at each fixed age.

This imports the exact GBC paired contrast algebra into the present observation. It does not by itself bound an unbounded raw-power first variation multiplying a native Bregman measure.

## 6. Weighted age schedule and the fine noise face

Choose \(p>0\) fixed so small that
\[
 \gamma:=p\Gamma_*<1.
\]
Let \(A=A(\alpha)\to\infty\) with \(A=o(\log(1/\alpha))\), and set
\[
 r_f=e^{-\sigma K A},\qquad \zeta=e^{-BA},
 \qquad Bp>\gamma\sigma K.
 \tag{21}
\]
The constants \(B,K\) are fixed after \(p\). The covariance amplitude \(\theta\) stays fixed and small. Multiplying the adverse CP/seed term in (18) by the exact DFG integrating factor \(r^{-\gamma}\) gives
\[
 \int_{r_f}^{r_0}r^{-\gamma}
               {C_pm\zeta^p\over r}\,dr
 \le {C_pm\over\gamma}
          e^{-(Bp-\gamma\sigma K)A}\longrightarrow0.
 \tag{22}
\]
There is no competing exponential enlargement of the observation noise: the smallness is in the frequency of the seed marks.

For a fixed integer \(k\ge1/p\) with \(k<M-n\), the normalized seed satisfies
\[
 E|S_r^{-1}P_r|^k\le C_k\zeta.
 \tag{23}
\]
Choose a noise cutoff \(R_A=e^{\ell A}\), \(\ell>0\). The bad-noise probability is
\[
 \delta_A\le C e^{-c e^{2\ell A}}
                  +C_k\zeta e^{-k\ell A}.
 \tag{24}
\]
On the complementary event, velocity noise is bounded by
\(C r_f^{1/\sigma}e^{\ell A}\), and spatial noise by
\(C r_f^{1+1/\sigma}e^{\ell A}\). Taking \(K>\ell\) gives exponential physical shrinkage. The sharper condition on \(K-\ell\) required by the native sharp-field/early-gray separation must still be checked in that application.

If the genuinely good native inputs supply at most ONE color at each output, their raw power risk is exactly zero. For a full input population of mass \(m\), the bad-input mass is at most \(m\delta_A\). Restoring those bad inputs to the good subpopulation costs at most
\(C_p m\delta_A^p\), by the small-mass power bound (or PSC30). Its weighted fine price is therefore zero for fixed bounded \(m\) under (21):
\[
 r_f^{-\gamma}\delta_A^p\longrightarrow0.
 \tag{25}
\]
The Gaussian part decays faster than every exponential in \(A\); the seed part has exponent
\(Bp+kp\ell-\gamma\sigma K>0\).
This is a conditional fine NOISE calculation. It does not establish the asserted one-color property or pay original phase exits, opposite-color receivers, or a height-source term.

## 7. Remaining native obligation

The conservative current (18), the complete mixed contrast (20), and the noise schedule (21)–(25) are established auxiliary inputs. They avoid both the Gaussian inverse-tail problem and the need to enlarge DFG's small covariance.

The actual native proof still needs a legal same-law estimate for the unbounded raw-power first variations on the height/clock Bregman measures and true receiving/death laws. PSC30 now gives an exact power source-production comparison, but its small-mass estimate is unweighted in age; using it against \(r^{-\gamma}\) is an additional obligation when the small mass is only a negative power of \(A\). A bounded-first-variation cap cannot be imported without its own retained-Fisher theorem: the new CPC30/CCO30 countertests show why the abrupt zero-baseline cap fails.

### Sources

- RPG30 v2: 7930c902a718342621f1e93d6f68b8336f39acd0.
- DFG28: 6c45f5ef67f64b5b5614a29d4c998a536cff4dde; independent audit d079346626a01ce157b3bf7fb429b8894feda97b.
- GBC30: 75938f0c5391498ee283f78d9a18ec1b32963c8e; independent audit e22841bd989f1385b09309903fb13bfd1103a985.
- PSC30: c700e70f2b6c7163011755ad58ea450544963f86.
- PST30: 2e80b5334d8780fb3fd05042907d149b09a04bea; independent audit d103379463d919fb37eb5de8f68d36d75914449e.

Version 2 clarifies the exact mass homogeneity of the bad-noise fine face and adds the frozen PST citation. It makes no change to the current or kernel estimates.
