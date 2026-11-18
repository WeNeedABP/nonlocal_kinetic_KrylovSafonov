# VHC30 — Exact homogeneous future equation with a divergent selected remainder

**18 November 2026, v4. Status: proved one-color auxiliary calibration;
independent audit requested.**

This strengthens FTM's stationary small-source calibration in one
specific direction: the ORIGINAL equation now has source exactly zero
on the entire future strip. Its original scalar row is smooth, uniformly
elliptic, and even independent of mark radius. The prescribed smooth
CPB selected row nevertheless has a canonical angular remainder whose
actual GMR norm, including after deterministic centering, diverges.
All original material work and the actual nonnegative corrected clock
are \(O(\alpha^2)\).

The construction has only one positive near-constant height and no
two-anchor or complementary two-color normalization. It does not
exclude a different feature decomposition or a class-preserving
control. In particular, its original scalar-row class already has
restricted regularity results. This is not a target counterexample.

Sources: FTM30 v3 e19e3c22b8541480a637a54dddcc1d40679eba7f;
GMR30 fe2c365ba0b30b0a3c7dbbf0ee457f969ed67447;
LVO30 a8109ded0588cddb0ccd0b7205248b1bae4ef728.
Versions 1 and 2 are preserved as 4c8d0a2474046f66a45f2fb35c4154ad5fe50b20
and b753a0082d5fb4cecbf77f9199d9621ef6523720.
Version 3 is preserved as 1c5835786ec57593809b6c46d7502da8fe4a7962.
It used tanh with the correct time profile, a valid selector variant,
but incorrectly identified that smoothing function as the saved CPB law.
This version corrects the actual smoothing function to the exact CPB1
in CPB v2, blob 9c264371414cff9e6206dfe9c9abb6c36147c00d:
\[
 \psi(s)=\frac{s}{\sqrt{1+s^2}},\qquad
 \varepsilon(t)=\frac{\alpha^2}{(1+t)^2}.
\]
The proof uses only odd monotonicity, \(0<\psi'(s)=(1+s^2)^{-3/2}\le1\),
\(s\psi(s)\ge |s|-1\), a positive derivative lower bound on fixed
bounded intervals, and saturation at a fixed finite argument.
All these hold for this exact function. No exponential rate of
saturation is used; all conclusions persist with structural constants.
The real-mark phase-arc lemma in Section 4 was derived independently
by /root/communication; its complete proof is included here.

## 1. A smooth forcing supported away from a slow-mode zero

Work in one velocity dimension with fixed \(0<\sigma<2\),
\(0<\lambda<\Lambda\), \(m=(\lambda+\Lambda)/2\), and
\[
 L_\sigma f=\frac12\int_{\mathbb R}\delta_w^2f\,|w|^{-1-\sigma}dw,
 \qquad L_\sigma\cos(kv)=-c_\sigma |k|^\sigma\cos(kv).
\]
All functions in this section are smooth and \(2\pi\)-periodic.

Choose a fixed nonnegative cutoff \(\chi\), supported where
\(\cos v\ge1/2\), and equal to one on a fixed neighborhood \(J\)
of \(v=0\). Let
\[
 a_n=\frac{\int_0^{2\pi}\chi(v)\cos(nv)\,dv}
           {\int_0^{2\pi}\chi(v)\,dv},\qquad
 f_n(v)=\chi(v)[\cos(nv)-a_n],\qquad n\in\mathbb N.
\]
Then \(f_n\) has mean zero, is supported away from every zero of
\(\cos v\), and \(|a_n|\le C_M n^{-M}\) for every fixed \(M\).

Define the mean-zero periodic inverse
\[
 \widehat h_n(k)=
   -\frac{n^{\sigma-2}\widehat f_n(k)}{c_\sigma |k|^\sigma}
       \quad(k\ne0),\qquad \widehat h_n(0)=0 .
                                                               \tag{1}
\]
It satisfies the EXACT full-line periodic identity
\[
 L_\sigma h_n=n^{\sigma-2}f_n.                                 \tag{2}
\]
For \(r=0,1,2\),
\[
 \left\|\partial_v^r
   \left[h_n+c_\sigma^{-1}n^{-2}\chi(v)\cos(nv)\right]\right\|_\infty
                  \le C_r n^{r-3}.                           \tag{3}
\]
Here and below constants may depend on the fixed cutoff.

For completeness, split its Fourier series into the two bands
\(|k-n|\le n/2\), \(|k+n|\le n/2\), and their complement. In either
band, the multiplier difference
\[
 n^{-2}\left[1-(n/|k|)^\sigma\right]
\]
times \(|k|^r\) is bounded by
\(C n^{r-3}|k\mp n|\). Summing against the rapidly decaying Fourier
coefficients of \(\chi\) gives (3). On the complement, those coefficients
and \(a_n\) decay faster than any power; the possible small nonzero
integers \(k\) cause no singular denominator below one. Taking a
sufficiently high fixed decay order bounds that entire remainder
by the same right side. The absent zero Fourier coefficient changes
the approximation only by a rapidly decaying constant.

In particular,
\[
 \|h_n\|_\infty\le Cn^{-2},\quad
 \|h_n'\|_\infty\le Cn^{-1},\quad
 \|h_n''\|_\infty\le C,\quad
 \sup_v\int|\delta_w^2h_n(v)|\,\nu_\sigma(dw)
                                      \le Cn^{\sigma-2}.        \tag{4}
\]
The last assertion uses the full-mark bound
\(|\delta_w^2h_n|\le C\min(|w|^2,n^{-2})\).
On \(J\), where \(\chi=1\),
\[
 h_n''(v)=c_\sigma^{-1}\cos(nv)+O(n^{-1})                 \tag{5}
\]
uniformly.

## 2. The ORIGINAL homogeneous equation on the whole strip

Set \(\nu=mc_\sigma\), and define for \(0\le t\le1\)
\[
 H_n(t,v)=G\alpha+\alpha^2[e^{\nu t}\cos v+h_n(v)].               \tag{6}
\]
The original row is the scalar
\[
 k_n(t,v)=
 \frac{m}{1-
       n^{\sigma-2}f_n(v)/(c_\sigma e^{\nu t}\cos v)} .           \tag{7}
\]
The quotient \(f_n/\cos v\) is defined as zero off its support.
Because that support stays away from the cosine zeros, this defines
a smooth periodic function. For all sufficiently large \(n\),
\[
 \lambda\le k_n(t,v)\le\Lambda,\qquad
 \|k_n-m\|_\infty\le C n^{\sigma-2},                            \tag{8}
\]
uniformly on the entire strip. The fixed positive distance from \(m\)
to each ellipticity endpoint is used here.

Equations (2) and (7) give, with no residual source,
\[
 TH_n+L_{k_n}H_n=0,\qquad
 L_{k_n}=k_n(t,v)L_\sigma .                                   \tag{9}
\]
Indeed \(TH_n=\alpha^2mc_\sigma e^{\nu t}\cos v\) and
\(L_\sigma H_n=\alpha^2[-c_\sigma e^{\nu t}\cos v+
n^{\sigma-2}f_n(v)]\). The field is independent of \(x\), so the
material derivative is its ordinary time derivative.

Uniformly in \(n\),
\[
 |H_n-G\alpha|\le C\alpha^2,\quad
 \|TH_n\|_\infty+\|A_{H_n}\|_\infty\le C\alpha^2.                \tag{10}
\]
For alpha small, it is positive, of size \(G\alpha\), and below \(1/4\).
Its ordinary velocity Lipschitz bound is also \(C\alpha^2\).
All these are full-strip statements for the exact homogeneous
original equation.

## 3. The prescribed selected row and its exact corrected clock

Let \(r_0(w)=\min(w^2,1)\) and
\(\varepsilon(t)=\alpha^2/(1+t)^2\), and use the saved smooth CPB selector
\[
 q_n(t,v,w)=m-\frac{\Lambda}{2}
      \psi\!\left(\frac{\delta_w^2H_n(t,v)}
                              {\varepsilon(t) r_0(w)}\right).
                                                               \tag{11}
\]
It lies in \([\ell,U]=[\lambda/2,\Lambda+\lambda/2]\), is even,
and retains the complete stable mark line.

Since the ORIGINAL row (7) is in \([\lambda,\Lambda]\),
\[
 (T+L_{q_n})H_n
  =\frac12\int\delta_w^2H_n
             \left[m-k_n-\frac{\Lambda}{2}\psi
                    \left(\frac{\delta_w^2H_n}{\varepsilon(t)r_0(w)}\right)
             \right]\nu_\sigma(dw)
  \le-\frac{\lambda}{4}A_{H_n}+C_{\rm reg}\alpha^2,              \tag{12}
\]
where one may take
\(C_{\rm reg}=(\Lambda/4)\int r_0(w)\nu_\sigma(dw)<\infty\).
This uses \(s\psi(s)\ge |s|-1\),
\(|m-k_n|\le(\Lambda-\lambda)/2\), and
\(\varepsilon(t)\le\alpha^2\).

Define the usual deterministic source-corrected height
\[
 \widehat H_n=H_n-C_{\rm reg}\alpha^2 t,\qquad
 K_n=C_{\rm reg}\alpha^2-TH_n-L_{q_n}H_n .
\]
Its second differences, and hence the selected row, are unchanged.
Exactly,
\[
 (T+L_{q_n})\widehat H_n=-K_n,\qquad
 \frac{\lambda}{4}A_{H_n}\le K_n\le C\alpha^2.                 \tag{13}
\]
For alpha small, \(\widehat H_n\) remains positive and comparable
to \(G\alpha\). All actual native work and its full nonnegative clock
on a fixed strip are \(O(\alpha^2)\), and become \(o(\alpha)\).
The raw original field in (9), not the harmlessly corrected height,
is the one satisfying the exact source-zero original equation.

Conservative actual laws for (11) can be obtained by restoring
\(\ell\) below a mark cutoff, finite interlacing, and compactness
as in FTM. Generator convergence on Euclidean compact smooth tests
uses the uniform \(O(\eta^{2-\sigma})\) paired small-mark bound.
Start the actual law at \(V_0=0\), and put \(X_t=\int_0^tV_sds\).
No replacement by a stationary or reference law is made below.

## 4. A real-jump lower bound for both phase signs

For ANY actual predictable even row in \([\ell,U]\), there are
structural constants \(c_0,p_0>0\) such that, with
\(\tau_n=c_0n^{-\sigma}\),
\[
 \mathbb P(\cos(nV_t)\ge1/2)\ge p_0,\qquad
 \mathbb P(\cos(nV_t)\le-1/2)\ge p_0,\qquad t\ge \tau_n.             \tag{14}
\]
To see this using actual marks, extract the real lower jump channel
with constant density
\[
 j_n=\ell(4\pi/n)^{-1-\sigma}
\]
on \(2\pi/n<|w|<4\pi/n\). It is bounded above by the true
compensator density. Its total rate is \(a_n^{\rm jump}\asymp
\ell n^\sigma\), and its receiving phase modulo \(2\pi/n\)
is uniform conditional on the pre-jump history. Independent marking
of the actual jumps realizes this lower channel without changing
the original process.

In the first half of \([t-\tau_n,t]\), count channel jumps whose receiver
falls in a fixed buffered positive-cosine arc and whose subsequent
actual velocity displacement stays below the buffer divided by \(n\).
The original bounded-row maximal estimate, conditionally at that
real stopping time, makes the latter probability at least \(3/4\)
when \(c_0\) is small. Thus the successful count has mean at least
a fixed multiple of \(a_n^{\rm jump}\tau_n\). The total channel count
has second factorial moment at most \((a_n^{\rm jump}\tau_n)^2\).
The elementary inequality
\[
 \mathbb P(N\ge1)\ge\mathbb EN-\tfrac12\mathbb E[N(N-1)]
\]
therefore gives a fixed positive probability of a successful mark
after decreasing \(c_0\) once more. Every success puts the final
phase in the outer arc where cosine is at least \(1/2\). The negative
arc gives the second assertion. All post-reset dynamics and jumps
are the actual original ones. The constant-intensity channel count
identity follows directly from its deterministic compensator.

Choose a fixed \(T_0>0\) sufficiently short. The same original maximal
bound, starting from \(V_0=0\), makes
\(\mathbb P(V_t\notin J)\le p_0/2\) for every \(t\le T_0\).
Consequently, for \(\tau_n\le t\le T_0\), both events
\[
 V_t\in J,\quad \cos(nV_t)\ge1/2,
 \qquad\text{and}\qquad
 V_t\in J,\quad \cos(nV_t)\le-1/2                         \tag{15}
\]
have probability at least \(p_0/2\). The constants \(T_0,c_0,p_0\)
are independent of \(n,\alpha\).

## 5. Canonical remainder on that same evolving law

The actual angular limit of (11) is
\[
 q_{{\rm ang},n}(t,v)
    =m-\frac{\Lambda}{2}\psi\left(\frac{(1+t)^2\partial_{vv}H_n}{\alpha^2}\right).
\]
For \(v\in J\), its argument is
\[
 S_0=(1+t)^2[-e^{\nu t}\cos v+c_\sigma^{-1}\cos(nv)+O(n^{-1})].
\]
For \(0<|w|\le c_1<1\), the true selector argument is
\[
 S_w=(1+t)^2\left[-e^{\nu t}\cos v\,\frac{2(1-\cos w)}{w^2}
                     +\frac{\delta_w^2h_n(v)}{w^2}\right].
\]
Equations (3)–(5) give, uniformly for \(C_0/n\le |w|\le c_1\),
\[
 S_0-S_w=(1+t)^2\left[c_\sigma^{-1}\cos(nv)
                         +O(n^{-1}+c_1^2+C_0^{-2})\right].            \tag{16}
\]
Both arguments stay in a fixed bounded interval. Choose the fixed
\(c_1\) small, \(C_0\) large, and then \(n\) large, so that the error
inside the brackets in (16) is less than \(1/(4c_\sigma)\).
The extra factor \((1+t)^2\) stays between one and four. \(\psi\) has a fixed positive
derivative lower bound on this bounded interval.

It follows that the actual error \(e_n=q_n-q_{{\rm ang},n}\) has
opposite signs and magnitude at least a fixed \(e_*>0\) on the
two events in (15). Hence at every \(\tau_n\le t\le T_0\),
\[
 \mathbb E|e_n(t,V_t,w)|^2\ge c,\qquad
 \operatorname{Var}(e_n(t,V_t,w))\ge c
            \quad(C_0/n\le|w|\le c_1).                         \tag{17}
\]
For the variance use two independent copies and restrict
\(\tfrac12\mathbb E(e_n-e_n')^2\) to the two opposite-sign events.

For each fixed \(0<\kappa<1\), GMR's actual norm, with either this
second moment or its centered variance, is therefore at least
\[
 c\int_{\tau_n}^{T_0}\!\int_{C_0/n}^{c_1}
                  r^{-1-\sigma\kappa}\,dr\,dt
                    \ge c_\kappa T_0 n^{\sigma\kappa}-C_\kappa .
                                                               \tag{18}
\]
Indeed the error is bounded, while its moment and variance have a
structural positive lower bound on this band. The factor
\(1+\log(E_0^2/M)\) in GMR is then bounded and at least one.
The same conclusion holds for GMI and the deterministic GHR envelope.
At the formal \(\kappa=0\) endpoint the growth is logarithmic.

## 6. Scope and the remaining genuine hypothesis

The original source is EXACTLY zero. Both raw and corrected heights
are uniformly small and positive on the whole future strip. The
actual selected law, original field, and nonnegative corrected clock
are all retained, and every stable mark is included.

Nevertheless this is only a canonical-reference obstruction. It
does not exclude a different intrinsic feature decomposition, or
the angular class-preserving controls available for the ORIGINAL
scalar row. Most importantly it supplies no two separated normalized
anchors and no complementary two-color occupation. Those hypotheses
cannot be dropped from any intended actual-future repair of the
unrestricted research argument.
